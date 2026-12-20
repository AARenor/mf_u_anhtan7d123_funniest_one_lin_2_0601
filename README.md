[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/AARenor/mf_u_anhtan7d123_funniest_one_lin_2_0601/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/AARenor/mf_u_anhtan7d123_funniest_one_lin_2_0601/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

# Alarm clock review

This program writes one short alarm-clock review for a make.fun bounty. It uses only the Python 3.13 standard library and does not open a network connection.

## Run

Create a folder named `out` and point the program at it:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` selects the output folder. When that variable is unset, the program uses `OUTPUT_DIR` if it is set, and otherwise writes under `/output`. The chosen folder is created when it is missing. The character count is printed on stderr.

## `out/entry.txt`

The file is UTF-8. It contains the review and no trailing newline, so the last byte is the final character of the sentence rather than a line feed.
