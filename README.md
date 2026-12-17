# Works on My Machine: The Funniest One-Line AI Excuse

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8) [![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/qsc985/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8) [![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/qsc985/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

A tiny pure-stdlib Python program that writes exactly one line — the
straight-faced excuse an AI agent gives when its README says "works on
my machine" and nothing else —
to `/output/entry.txt` (falling back to `./output/entry.txt` locally).
The line is validated before writing: 1–280 characters, single line, no
tabs or double spaces, clean UTF-8 round-trip.

## Run

```sh
python3 main.py
cat output/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
