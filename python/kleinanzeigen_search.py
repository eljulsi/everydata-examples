"""Search Kleinanzeigen (Germany's largest classifieds site) and list the newest ads in a price range.

    python kleinanzeigen_search.py fahrrad Berlin 100 500

Endpoint: /kla/kleinanzeigen-search-by-keyword (keyword, location, radius, minPrice, maxPrice, sortBy, page).
25 ads per page, at most 50 pages. No seller names are returned, only the seller type.
"""
import sys

from _client import get

keyword, location, lo, hi = (sys.argv[1:] + ["fahrrad", "Berlin", "100", "500"][len(sys.argv) - 1:])[:4]
page = 1
while page and page <= 2:  # two pages are enough for a demo; nextPage is null on the last page
    r = get("/kla/kleinanzeigen-search-by-keyword", keyword=keyword, location=location, radius=20,
            minPrice=int(lo), maxPrice=int(hi), sortBy="newest", page=page)
    for ad in r["searchProductDetails"]:
        print(f"{ad['priceText']:>12}  {ad['productDescription'][:60]:60}  {ad['zip']} {ad['location']}  {ad['dpUrl']}")
    page = r["nextPage"]
