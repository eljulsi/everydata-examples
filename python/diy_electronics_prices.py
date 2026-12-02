"""Monitor prices at OBI (DIY) and reichelt (electronics) and append them to a CSV – run it daily via cron.

    python diy_electronics_prices.py prices.csv

Endpoints: /obi/obi-lookup-product and /rch/reichelt-lookup-product (productId = article number or url).
"""
import csv
import datetime as dt
import sys

from _client import get

WATCHLIST = [
    ("/obi/obi-lookup-product", "1183516"),        # Worx WX100 cordless drill
    ("/rch/reichelt-lookup-product", "359846"),    # Raspberry Pi 5 B, 8 GB
]

out = sys.argv[1] if len(sys.argv) > 1 else "prices.csv"
with open(out, "a", newline="") as f:
    w = csv.writer(f)
    for path, product_id in WATCHLIST:
        p = get(path, productId=product_id)
        row = [dt.date.today().isoformat(), p["soldBy"], p["productId"], p["productTitle"][:60],
               p["price"], p["currency"], p["available"], p.get("deliveryMessage")]
        w.writerow(row)
        print(*row, sep=" | ")
