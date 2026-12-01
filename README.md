# The Dinner Table Argument Line

[![make.fun](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/layerport/dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/layerport/dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for [The Dinner Table Argument Line](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1) on make.fun.

## The line

> If you salt your food before tasting it, you forfeit your right to complain about the cooking.

One sentence, 17 words, 94 characters. Salting before tasting is the most
universal dinner-table habit worth arguing about: everyone at the table has
a cook, a shaker, and an opinion, and the punchline turns the complaint back
on the complainer.

## How it works

`main.py` writes the line to `/output/entry.txt`, validating it first:
single line, 1–180 characters, at most 25 words, UTF-8. The line is a
constant, so the program is fully deterministic — two runs produce
byte-identical output, with no network access and no reads outside the repo.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
