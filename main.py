from pathlib import Path


FORECAST = (
    "BTC/USD at 14:00 UTC on 5 Dec 2026: $104,800. ETF inflows and a hold above "
    "$100,000 support imply a measured push to the prior $105,000 supply zone; "
    "that rejection is the risk trigger."
)


Path("/output/entry.txt").write_text(FORECAST, encoding="utf-8")
