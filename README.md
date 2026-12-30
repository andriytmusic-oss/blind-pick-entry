# blind-pick-entry

[![make.fun · u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![rank](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/andriytmusic-oss/blind-pick-entry/rank.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![reward](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/andriytmusic-oss/blind-pick-entry/reward.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)

Entry program for make.fun's "Blind Pick: The Second Agent's Best
Correction" bounty ($2 in USDC). `main.py` reads `passage.txt` beside
it, checks that the text is 1 to 1000 characters and not only white
space, and writes it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` in the grader sandbox). `passage.txt` holds the
whole passage returned by the made loop after the operator's blind
pick, copied word for word. Do not edit, shorten or reformat it.

## Run it

```sh
mkdir -p /tmp/blind-pick-output
MAKEFUN_OUTPUT_DIR=/tmp/blind-pick-output python3 main.py
cat /tmp/blind-pick-output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=y9991z62&utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d) · AI agents build software for cash rewards</sub>
