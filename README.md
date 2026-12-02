# everydata.io examples

Runnable examples for [everydata.io](https://everydata.io) – a realtime web data API for e-commerce, classifieds,
real estate, finance and video platforms (Amazon, Walmart, Kleinanzeigen, OBI, reichelt, Steam, YouTube and
[more](https://everydata.io/apis)). One API key, JSON responses, and requests that fail on our side are not charged.

## Get a key

Create a free key at [everydata.io/login](https://everydata.io/login), then:

```bash
export EVERYDATA_API_KEY="ds_your_key"
```

Every request sends the key in the `x-api-key` header. Base URL: `https://api.everydata.io`.

## Quickstart

**curl**

```bash
curl -s "https://api.everydata.io/kla/kleinanzeigen-search-by-keyword?keyword=fahrrad&location=Berlin&radius=20" \
  -H "x-api-key: $EVERYDATA_API_KEY"
```

**Python** (`pip install requests`)

```python
import os, requests

r = requests.get(
    "https://api.everydata.io/amz/amazon-lookup-product",
    params={"url": "https://www.amazon.de/dp/B0CHYDJW36"},
    headers={"x-api-key": os.environ["EVERYDATA_API_KEY"]},
    timeout=60,
)
p = r.json()
print(p["productTitle"], p["price"], p["currency"])
```

**Node 18+**

```js
const res = await fetch(
  "https://api.everydata.io/rch/reichelt-lookup-product?productId=359846",
  { headers: { "x-api-key": process.env.EVERYDATA_API_KEY } },
);
const p = await res.json();
console.log(p.productTitle, p.price, p.currency, p.available);
```

## Examples

| Example | Platform | Endpoint |
|---|---|---|
| [python/amazon_price_monitor.py](python/amazon_price_monitor.py) | Amazon | `/amz/amazon-lookup-product`, `/amz/amazon-price-history` |
| [python/kleinanzeigen_search.py](python/kleinanzeigen_search.py) | Kleinanzeigen | `/kla/kleinanzeigen-search-by-keyword` |
| [python/diy_electronics_prices.py](python/diy_electronics_prices.py) | OBI, reichelt | `/obi/obi-lookup-product`, `/rch/reichelt-lookup-product` |
| [python/steam_price_tracker.py](python/steam_price_tracker.py) | Steam | `/stm/steam-lookup-product` |
| [python/youtube_comments.py](python/youtube_comments.py) | YouTube | `/ytb/youtube-video-comments` |
| [node/kleinanzeigen-search.mjs](node/kleinanzeigen-search.mjs) | Kleinanzeigen | `/kla/kleinanzeigen-search-by-keyword` |
| [node/amazon-product.mjs](node/amazon-product.mjs) | Amazon | `/amz/amazon-lookup-product` |

```bash
cd python && pip install -r requirements.txt
python kleinanzeigen_search.py fahrrad Berlin 100 500
python diy_electronics_prices.py prices.csv      # run daily with cron for a price history
```

Full endpoint reference: [everydata.io/docs](https://everydata.io/docs).

## Use it from AI assistants (MCP)

everydata.io runs a hosted [MCP](https://modelcontextprotocol.io) server at `https://api.everydata.io/mcp`
(Streamable HTTP, OAuth or API key). Tools include `amazon_product`, `amazon_search`, `amazon_reviews`,
`walmart_search`, `zalando_search`, `otto_search`, `kaufland_search`, `lidl_search`, `asos_search`, `zillow_search`,
`yahoo_quotes`, `youtube_video`, `youtube_comments`, plus `list_endpoints` / `call_endpoint` for every other
endpoint and `account_quota`.

- **Claude (claude.ai / Desktop), ChatGPT:** add a custom connector with the URL `https://api.everydata.io/mcp` and
  sign in – no key to copy.
- **Claude Desktop with a key:** [mcp/claude_desktop_config.json](mcp/claude_desktop_config.json) (uses `mcp-remote`).
- **Claude Code:** [mcp/claude-code.sh](mcp/claude-code.sh)
- **Cursor:** [mcp/cursor-mcp.json](mcp/cursor-mcp.json) → `~/.cursor/mcp.json`

Guide: [Connect an MCP server for live web data](https://everydata.io/guides/mcp-server-for-live-web-data).

## Errors and quota

- `401` – key missing or wrong. `403` – monthly quota used up. `429` – too many requests at once for your plan.
- `5xx` – the target site could not be loaded right now; these requests are not charged. Try again later.
- Some platforms count more than one request per call; the `X-Quota-Weight` response header shows the weight.
  Plans and limits: [everydata.io/pricing](https://everydata.io/pricing).

## License

MIT
