# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com), in Python, one folder per year.

Inputs and puzzle text are not included, per [adventofcode.com/about](https://adventofcode.com/about);
they're fetched at runtime with [aocd](https://github.com/wimglenn/advent-of-code-data).

## Layout

```
2021/Day-1/
2021/Day-2/
…
2025/Day-11/
2026/Day-/Stars.py    # template for new days
```

Each `<year>/Day-N/` holds that day's solution (`Stars.py` in most days). `<year>/Day-/` is the starting template for the year.

## Setup

```bash
uv venv && source .venv/bin/activate && uv pip install -r requirements.txt
```

### Session token

aocd needs your adventofcode.com session cookie. It reads it from the `AOC_SESSION` environment variable, or
from `~/.config/aocd/token`. Keep it out of this repo.

- Automatic: `uv pip install browser-cookie3`, then run `aocd-token` (works with Chrome, Firefox or Edge).
- Manual: in the browser devtools on adventofcode.com, open Cookies, copy the value of `session` into
  `~/.config/aocd/token`, then `chmod 600 ~/.config/aocd/token`.

Check it works: `aocd 1 2025 | head -2`.

## Daily use

```bash
2026/new_day.sh N && cd 2026/Day-N   # copy the template; days 1-12 (1-25 up to 2024)
python Stars.py        # run on your input
python Stars.py a      # run and submit part 1
python Stars.py b      # run and submit part 2
python Stars.py e      # run on the example in test-data.txt (get it with `aocd N 2026 -e`)
```

Run it from inside the day folder: the year and day are read from the folder names.
`test-data.txt` and the `profilingN.prof` output are git-ignored.

2021–2023 read a local `data.txt` instead of using aocd; fetch it with `aocd N YYYY > data.txt`.
