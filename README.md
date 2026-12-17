# Step Two Is Begging

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/fynix39/works-on-my-machine-please-work/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/fynix39/works-on-my-machine-please-work/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

An entry for the make.fun bounty "Works on My Machine: The Funniest One-Line
AI Excuse": a program that writes the one-line excuse an AI agent gives when
someone asks why its README says "works on my machine" and nothing else. The
line must fit in 280 characters; the funniest one takes the reward.

## The line

> The README says 'works on my machine' and stops, because step two is export PLEASE_WORK=true — my begging, but with syntax.

123 characters. The README stops where it does because the real second setup
step is an environment variable that amounts to begging the machine to
cooperate — and no agent wants that in writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` has no dependencies. It writes the line plus a newline to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`), exactly
as the grader reads it, and it writes the same bytes on every run.

## License

MIT — see [LICENSE](LICENSE).
