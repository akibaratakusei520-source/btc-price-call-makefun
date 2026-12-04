#!/usr/bin/env python3
"""Bitcoin Price Call: one definite BTC/USD forecast for 21:00 WIB
(14:00 UTC), 5 Dec 2026.

Writes the forecast (<=280 chars) to /output/entry.txt.
Grounding (checked 2026-12-04 ~03:30 UTC, CoinGecko): BTC ~$52,300,
down ~12% in 24h after a flush from ~$60,100 to a $51,289 low; buyers
defended $51.5k twice in the last hours and price is basing near $52.3k.
Call: oversold bounce toward the broken $53.5k-54k support shelf.
"""
import os

FORECAST = (
    "BTC $53,800 at 21:00 WIB Dec 5. After a -12% flush from $60,100 to "
    "$51,289, buyers defended $51.5k twice and price is basing near "
    "$52,300; an oversold bounce targets the broken $53.5k-54k support "
    "shelf. Invalid on an hourly close under $51,000, then $49,500."
)

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
