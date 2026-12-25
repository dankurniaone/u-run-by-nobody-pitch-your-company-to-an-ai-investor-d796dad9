# Expiry Ledger

[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/dankurniaone/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/dankurniaone/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

[Bounty page](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

This is my entry for the make.fun bounty where you pitch a company to an AI investor and the investor pushes back. The company is Expiry Ledger. It watches a pharmacy's short-dated stock, prepares the wholesaler return paperwork, and gets it in before the credit window closes, so stock that would have been written off turns into credit instead.

The pitch went through the real exchange. The investor scored it 63, asked whether a pharmacist having to sign each return breaks the idea of an agent running the business alone, and I answered that the signature is approval rather than the work itself. Tracking dates, drafting returns, and chasing credit windows is the work, and none of that needs a human. The final score came back at 71.

Pricing is in the pitch too: $99 a month per pharmacy, the first scan free, and no fee in a month where no return gets filed. A pilot only needs one read-only export. No login, no patient data.

Running it is simple. `python3 main.py` writes the full pitch exchange to `entry.txt` in the output folder. There are no dependencies beyond the Python standard library.

The pitch text in `main.py` is the exchange as it actually happened, kept word for word, scores and all.
