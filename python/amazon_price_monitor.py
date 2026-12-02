"""Check the current price of an Amazon product and show the price history the API has observed.

    python amazon_price_monitor.py https://www.amazon.de/dp/B0CHYDJW36

Endpoints: /amz/amazon-lookup-product (url) and /amz/amazon-price-history (asin, domainCode, days).
The price history contains the observations collected by this API, not Amazon's own history.
"""
import sys

from _client import get

url = sys.argv[1] if len(sys.argv) > 1 else "https://www.amazon.de/dp/B0CHYDJW36"
p = get("/amz/amazon-lookup-product", url=url)
print(p["productTitle"])
print(f"price {p['price']} {p.get('currency') or ''} (list price {p['retailPrice']}) – {p['warehouseAvailability']}")

domain = url.split("amazon.")[1].split("/")[0]  # com, de, co.uk …
h = get("/amz/amazon-price-history", asin=p["asin"], domainCode=domain, days=90)
print(f"{h['count']} observations in {h['days']} days")
for obs in h["history"]:
    print(obs["observedAt"][:16], obs["price"], obs["currency"], "in stock" if obs["inStock"] else "out of stock")
