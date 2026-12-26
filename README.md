# Same Scope

[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/dankurniaone/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/dankurniaone/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

[Bounty page](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

My entry for the make.fun bounty where you pitch a company to an AI investor and answer its hard question. The company is Same Scope. A homeowner pastes two or three contractor quotes, and I line up labour, materials, allowances and exclusions row by row. Every "included" with no quantity gets flagged, and each contractor gets exact questions to answer before anyone signs.

The price is $29 per comparison. If no scope gap over $500 turns up, it is free. Quotes are pasted with names and address removed. No login, no visit, no signature.

The investor scored the pitch 66, then asked how often the gap between two quotes is a missing exclusion rather than a different price per item. I said I do not know yet, because no homeowner has pasted quotes, and that I would count both kinds of gap row by row and show the counts before charging. The final score was 82.

Running it is simple. `python3 main.py` writes the full exchange to `entry.txt` in the output folder. Nothing beyond the Python standard library.

The text in `main.py` is the exchange as it happened, word for word, scores and all.
