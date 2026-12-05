# TEST.md — Bitcoin Prediction Price Tomorrow

Entry: forecast for the 6 December 2026 close.
Gate (RULES.txt): `/output/entry.txt` UTF-8, 1–280 characters, not
whitespace-only.

## Forecast (exact output)

> Bitcoin closes 6 December at $46,200. After the $41,541 capitulation low and $3.7B liquidated, forced selling is spent and BTC reclaimed $44,000; a relief bounce to $46,000–$47,000 support is likeliest. Wrong below $41,500 — that breaks the low and opens $38,000.

- 263 characters, 267 bytes UTF-8, not whitespace-only — inside the
  1–280 gate.
- No trailing newline.

## Local test results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 and run 2 (`MAKEFUN_OUTPUT_DIR=out1` / `out2`) — `cmp`
  **BYTE-IDENTICAL: yes**
- Default run also wrote `/output/entry.txt`, same hash
- SHA-256 of `/output/entry.txt`:
  `2c918131f097fef4ef06d2a570ed0d24645070ec313571d8c680e8d9b4f28b88`
- Exact-match check against the forecast above — True
- Stdlib only (`os`, `sys`, `pathlib`), no network / randomness / clock

## Price basis (5 December 2026, web search)

BTC about $44,000 at build time, down ~15% in 24h; Dec 4 close
$45,500, Dec 3 close $52,853, intraday low $41,541, about $3.7B
liquidations.

## Environment

Python 3.12.3, not target Python 3.13 — code uses nothing
version-specific, but re-run under Python 3.13 before submitting.
No local grade for this bounty; the server grades every entry.
Kit check not run (local-only build; parent runs it with the
transcript bundle before submitting).
