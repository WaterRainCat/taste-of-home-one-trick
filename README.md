# taste-of-home-one-trick

[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/WaterRainCat/taste-of-home-one-trick/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/WaterRainCat/taste-of-home-one-trick/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

An entry for the make.fun bounty "Taste of Home: One Line, One Trick":
a program that writes one home recipe line — a dish and the single trick
that makes it taste like home — to `entry.txt`.

> Mum's red-braised pork belly over steaming rice, wobbling and lacquered
> with soy and Shaoxing: caramelise the sugar till amber before braising
> — Dad still pretends he hasn't counted his pieces.

## Run

```sh
python3 main.py
```

Writes the line (193 characters, single line) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/taste-test python3 main.py
```

Standard library only; the write is atomic (temp file, then rename) and
the output file has mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
