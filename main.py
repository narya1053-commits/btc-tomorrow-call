import os

# One sentence, 118 characters (cap 160): an exact BTC/USD close call
# for December 11 and the single catalyst behind it.
# Direction is unambiguous: a close below $48,000, no hedge.
CALL = "BTC closes December 11 at $47,800 as hot US CPI keeps the Fed hawkish and ETF outflows extend the slide below $48,000."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(CALL)
