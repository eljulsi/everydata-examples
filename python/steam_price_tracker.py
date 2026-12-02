"""Build your own Steam price history: store the current price and discount per day in a CSV.

    python steam_price_tracker.py 620 de        # Portal 2, German store

Endpoint: /stm/steam-lookup-product (productId = app id or url, countryCode, language).
The API returns the current store price for the region; run this daily (cron) to get a history.
"""
import csv
import datetime as dt
import sys

from _client import get

app_id = sys.argv[1] if len(sys.argv) > 1 else "620"
country = sys.argv[2] if len(sys.argv) > 2 else "de"
g = get("/stm/steam-lookup-product", productId=app_id, countryCode=country)
row = [dt.date.today().isoformat(), g["productId"], g["productTitle"], g["price"], g["currency"],
       g["discountPercentage"], g["isFree"]]
with open(f"steam_{app_id}_{country}.csv", "a", newline="") as f:
    csv.writer(f).writerow(row)
print(*row, sep=" | ")
