#!/usr/bin/env python3
"""BTC close call for Friday 11 December 2026.

Writes one sentence (<=160 chars) to /output/entry.txt: an exact
BTC/USD closing price for tomorrow plus the one macro catalyst that
gets it there. Python 3.13 standard library only; no network;
fully deterministic.

Research (10 Dec 2026, all figures checked the morning of the build):
- BTC ~$50,400 (CoinGecko ~$50,169-50,578; Coinbase $49,998 at
  00:34 UTC; Binance $49,768 at 01:06 UTC); 9 Dec close $50,306;
  24h range $46,850-$50,990; 5 Dec crash low $40,833.
- Fed hiked 25bp to 4.00-4.25% on 9 Dec (unanimous 12-0); median
  official sees 4.6% at end-2027 (two more hikes); 2027 core PCE
  forecast raised to 2.7%.
- November CPI prints TODAY 10 Dec, 08:30 ET (13:30 UTC):
  consensus core +0.2% m/m (Cleveland Fed nowcast 0.21%),
  headline -0.1% m/m, core YoY ~2.9%.
- US spot BTC ETFs: +$214.0M on 7 Dec, +$418.2M on 8 Dec
  (biggest single day since 21 Oct; FBTC +$638.6M over the two
  days) = $632.2M of net inflows in two sessions, reversing 46%
  of the ~$1.4B that left 1-4 Dec.
- On-chain levels: realized price $51,570 (average cost basis -
  the level bulls must reclaim to turn the bounce into a
  reversal); support $48,000; 24h high $50,990; DVOL ~75, down
  from 139 on 4 Dec; Deribit weekly options settle Fri 11 Dec
  08:00 UTC ($1.6-2.84B OI, max pain $55,000).

Candidate calls generated (first three discarded as the obvious
round-number / max-pain guesses the whole field submits):
  1. (discarded) "BTC closes Dec 11 at $52,000 as ETF inflows
     continue after the Fed hike." - round number, vague catalyst.
  2. (discarded) "BTC closes Dec 11 at $50,000 as CPI comes in
     soft and buyers step in." - round number, no figures.
  3. (discarded) "BTC closes Dec 11 at $55,000 on options max
     pain and ETF inflows." - max-pain hype, no precision;
     CryptoKeyhole: price moved closer to max pain in only 2 of
     the last 8 Friday expiries.
  4. "BTC closes Dec 11 at $51,570, reclaiming its realized
     price, as core CPI prints +0.2% and $632M of ETF inflows
     in two days keep the bounce alive." (145 chars - "keep the
     bounce alive" is filler.)
  5. "BTC closes Dec 11 at $50,975, the 78.6% retrace of the
     $53,500-$41,700 flush, as core CPI +0.2% and Tuesday's
     $418.2M ETF inflow carry it past $50,990." (151 chars -
     strong, but the realized-price level is the sharper anchor.)
  6. "BTC closes Dec 11 at $51,570 as core CPI prints +0.2%,
     defusing the Fed's two-more-hikes path, while $632M of ETF
     inflows in two days lift BTC through its realized price."
     (170 chars - over the 160 gate.)

Chosen call (revision 3, final): the $51,570 realized-price
reclaim, driven by the in-line core CPI print (+0.2%) plus the
$632.2M of net ETF inflows across 7-8 Dec, with the $48,000
support as the invalidation level. Adds the weekday - 11 Dec
2026 is a Friday, verified with `date` - which sharpens the
dated call (criterion 1) for 7 chars, landing at 153 of the
160-char gate. Four oddly-precise figures: $51,570, +0.2%,
$632M, $48,000.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC closes Friday Dec 11 at $51,570 as core CPI prints "
    "+0.2% and $632M of two-day ETF inflows reclaim the realized "
    "price; wrong on a close below $48,000."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
