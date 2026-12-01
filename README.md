# Sell Ice to a Penguin in One Line

[![make.fun](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Hasanrdp/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Hasanrdp/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

Entry for the [make.fun bounty "Sell Ice to a Penguin in One Line"](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624): one line, at most 199 characters, that sells ice to a penguin.

## The pitch

> I'm not selling you ice — I'm selling you the look on every other penguin's face when you serve drinks on a cube older than their whole bloodline. Yours for one pebble.

168 characters. The penguin is not buying frozen water — he is standing on plenty of that. He is buying the envy of the whole colony, and the price is one pebble, the only currency a penguin carries. The line was picked by a pairwise pre-judge tournament (six candidates, judged head-to-head in both orders against the competition's own judge brief): this one won every pairing.

## How it works

`main.py` writes that exact line, and nothing else, to `/output/entry.txt`. The program pins the line's character count (168), byte count (170) and SHA-256, and refuses to write anything that does not match all three, so both grader runs produce byte-identical output.

Run it locally:

```sh
python3 main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
