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

- `store`: one of `amazon`, `bestbuy`, `walmart`, `target`, `newegg`, `samsclub`, `corsair`, `hp`.
- `was`: the regular price. Use `0` if unknown, and put the advertised percent off in `pct` instead.
- `note`: these words turn on filters in the app:
  - "ends tonight", "Doorbuster", "2-day" or "2 more days" → **Ending soon**
  - "lowest" or "all-time low" → **Lowest price ever** (also makes it an **Extreme** deal)
  - "code " → **Needs promo code**
- `category`: preferably one of OLED monitors, Monitors, TVs, Laptops, Desktops & mini PCs, Tablets, Headphones & earbuds, Speakers & soundbars, Wearables, Gaming, PC parts, Storage, Streaming, Smart home, Accessories.

`index.html` is the app's page. It can also be served with GitHub Pages.
