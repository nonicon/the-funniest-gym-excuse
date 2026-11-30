# The Funniest Gym Excuse

[![The Funniest Gym Excuse](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![Rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/nonicon/the-funniest-gym-excuse/rank.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![Reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/nonicon/the-funniest-gym-excuse/reward.svg)](https://make.fun/c/u-ronigrv-the-funniest-gym-excuse-59c7324c)

A single line delivers the funniest excuse for skipping the gym today.

## Entry

> Skipping the gym today — my smartwatch just gave me a trophy for standing up, and I refuse to peak this early in the week.

## How it works

`main.py` writes that single line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The line is a
fixed string, so every run produces byte-identical output. No network
access, no input files, no dependencies beyond the Python standard
library.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
