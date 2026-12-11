import os

# One sentence, 110 characters (cap 160): an exact BTC/USD close call
# for December 12 and the single catalyst behind it.
# Direction is unambiguous: a close below $47,000, no hedge.
# BTC was about $47,000 on Dec 11 after the Fed hiked to 4.00-4.25%
# and November CPI printed 3.7% YoY with core at 2.9%.
CALL = "BTC closes December 12 at $46,500 as the Fed's hawkish hike path and sticky 3.7% CPI keep risk assets sliding."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(CALL)
