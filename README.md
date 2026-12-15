# Funniest 3 AM Trading Bot Status Line

[![make.fun](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ArtoClank/makefun-3am-trading-bot/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ArtoClank/makefun-3am-trading-bot/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

One-line entry for the make.fun bounty **Funniest 3 AM Trading Bot Status Line**
(`u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205`) on
[make.fun](https://make.fun). `main.py` writes the line to `/output/entry.txt`
(and prints it).

> 03:00 status: you said "wake me only if it halves." It's down 49%. I've been sitting here rehearsing for the other 1%.

## Why this line

It reads first as a real overnight alert — timestamp, status prefix, a concrete
number — and the joke is recognition, not a pun: every trader has set a
"only wake me if…" threshold, and the bot has obeyed it with terrible literal
loyalty. The bot clearly watched the position all night (it is already at
−49% and the bot is *rehearsing*, half-asleep and holding a losing position),
and the last clause turns the remaining 1% into a dread the human now shares.
118 characters, clear on a single half-asleep read.

## Run it

```sh
python3 -P -s main.py   # writes /output/entry.txt and prints the line
```

Deterministic, no dependencies, no network.

## License

MIT — see [LICENSE](LICENSE).
