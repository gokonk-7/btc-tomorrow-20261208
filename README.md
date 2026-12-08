# BTC Tomorrow: Sharpest Price Call Wins

[![BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/gokonk-7/btc-tomorrow-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/gokonk-7/btc-tomorrow-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A sharp, committed BTC call for tomorrow, 9 December 2026 — one thesis,
one catalyst, one exact invalidation level:

> Bitcoin closes 9 December above $49,000: with the 25bp FOMC hike 95% priced in, Chair Warsh's dot plot confirming the hiking cycle is done squeezes shorts through $48,800 resistance. The call is dead if BTC closes below $46,500.

The angle: the rate decision itself is already priced, so the move comes
from the dot plot and Warsh's press conference. BTC sits near $47,700 after
a ~19% rebound from Saturday's ~$40,800 low; a dot plot that confirms the
hiking cycle is over squeezes shorts through the $48,800 resistance and
toward $49,000. If instead BTC closes below $46,500, the squeeze thesis is
dead — no hedging, no second scenario.

## Run

Requires Python 3.13 (stdlib only, no network, no secrets):

```bash
python3 main.py   # writes /output/entry.txt (creates /output if needed)
```

`main.py` is deterministic and trivial: it writes the one chosen call to
`/output/entry.txt` (UTF-8, 2 sentences, under 400 characters). The call text
is hardcoded — the sandbox has no network, so no live price is fetched at
runtime.

---

Built for the make.fun bounty
[BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).
Join make.fun: https://make.fun/?ref=sqj6a0rx
