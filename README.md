# Deal Tracker

The deal list for the Deal Tracker Android app. Each time the app opens, it downloads `deals.json` from this repo. If it can't, it shows the last list it saved.

## deals.json format

```json
{
  "updated": "Dec 1, 2026",
  "deals": [
    {
      "store": "amazon",
      "category": "Laptops",
      "brand": "Apple",
      "name": "Apple MacBook Air 13\" M5 (16GB/512GB)",
      "price": 999,
      "was": 1299,
      "pct": 0,
      "note": "Ends tonight",
      "source": "Tom's Hardware"
    }
  ],
  "sales": [
    { "store": "amazon", "title": "Amazon Cyber Monday", "detail": "Ends Dec 1 at midnight PT" }
  ]
}
```

- `store`: one of `amazon`, `bestbuy`, `walmart`, `target`, `newegg`, `samsclub`, `corsair`, `hp`, `bhphoto`, `lenovo`, `woot`.
- `was`: the regular price. Use `0` if unknown, and put the advertised percent off in `pct` instead.
- `note`: these words turn on filters in the app:
  - "ends tonight", "Doorbuster", "2-day" or "2 more days" → **Ending soon**
  - "lowest" or "all-time low" → **Lowest price ever** (also makes it an **Extreme** deal)
  - "code " → **Needs promo code**
- `category`: preferably one of OLED monitors, Monitors, Gaming laptops, Gaming desktops, Graphics cards, RAM, Keyboards, Mice, Gaming headsets, Tablets, TVs, Laptops, Desktops & mini PCs, Headphones & earbuds, Speakers & soundbars, Wearables, Gaming, PC parts, Storage, Streaming, Smart home, Accessories.

## Direct product links (optional, per deal)

`"url": "https://www.bestbuy.com/site/..."`: the item's own product page at that store. It must be https and on the store's website (amazon.com, bestbuy.com, walmart.com, target.com, newegg.com, samsclub.com, corsair.com, hp.com, bhphotovideo.com, lenovo.com, woot.com); anything else is ignored. Without a url, the app's button searches the store instead.

Only use a URL you actually saw in a search result or on a page, for the exact model and configuration. Never build or guess one. Prefer clean product pages: amazon.com/.../dp/ASIN, bestbuy.com/site/....p or /product/..., walmart.com/ip/..., target.com/p/..., newegg.com/p/....

## Price history (automatic)

Each deal has a `history` list of `{ "d": "2026-12-04", "p": 169.99 }`. Don't edit it by hand. After writing the new deals.json, run:

```
python3 tools/update_history.py
```

It matches each deal to yesterday's list (same store and name, or same url), carries its history and link forward, adds today's price, and removes links that aren't on the store's own website. Keep a carried-over deal's exact name so its history follows it.

## Expert reviews (optional, per deal)

Add a `reviews` list to any deal. The app averages every numeric score on a 5-star scale and shows awards and verdicts in a dropdown.

```json
"reviews": [
  { "source": "PC Gamer", "score": 91, "scale": 100, "verdict": "Short summary in your own words.", "url": "https://..." },
  { "source": "Tom's Hardware", "award": "Editor's Choice", "verdict": "...", "url": "https://..." }
]
```

- `score` and `scale` are optional; use them only when the review publishes a number (scale 5, 10 or 100).
- `award` is optional (Editor's Choice, Recommended, etc.).
- `verdict`: one short sentence, paraphrased, never copied. Under 200 characters.
- `url` must start with https:// and point to the review itself.
- Only attach reviews of the exact model in the deal. A predecessor or a similar model name doesn't count.

`index.html` is the app's page. It can also be served with GitHub Pages.
