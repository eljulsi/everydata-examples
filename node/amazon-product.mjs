// Amazon product details (price, rating, availability) with Node 18+.
//   EVERYDATA_API_KEY=ds_... node amazon-product.mjs https://www.amazon.de/dp/B0CHYDJW36
const key = process.env.EVERYDATA_API_KEY;
if (!key) throw new Error("Set EVERYDATA_API_KEY (free key: https://everydata.io/login)");

const url = process.argv[2] ?? "https://www.amazon.de/dp/B0CHYDJW36";
const res = await fetch(`https://api.everydata.io/amz/amazon-lookup-product?url=${encodeURIComponent(url)}`, {
  headers: { "x-api-key": key },
});
if (!res.ok) throw new Error(`${res.status}: ${await res.text()}`);
const p = await res.json();
console.log(p.productTitle);
console.log({ asin: p.asin, price: p.price, retailPrice: p.retailPrice, rating: p.productRating, reviews: p.countReview });
