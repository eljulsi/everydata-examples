// Search Kleinanzeigen ads with Node 18+ (built-in fetch).
//   EVERYDATA_API_KEY=ds_... node kleinanzeigen-search.mjs fahrrad Berlin
const key = process.env.EVERYDATA_API_KEY;
if (!key) throw new Error("Set EVERYDATA_API_KEY (free key: https://everydata.io/login)");

const [keyword = "fahrrad", location = "Berlin"] = process.argv.slice(2);
const params = new URLSearchParams({ keyword, location, radius: "20", sortBy: "newest" });
const res = await fetch(`https://api.everydata.io/kla/kleinanzeigen-search-by-keyword?${params}`, {
  headers: { "x-api-key": key },
});
if (!res.ok) throw new Error(`${res.status}: ${await res.text()}`);
const data = await res.json();
console.log(`${data.resultCount} ads, page ${data.currentPage} of ${data.lastPage}`);
for (const ad of data.searchProductDetails) {
  console.log(`${ad.priceText.padStart(12)}  ${ad.productDescription.slice(0, 60)}  ${ad.location}`);
}
