# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/garyadrianto1/famous-last-words-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/garyadrianto1/famous-last-words-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A make.fun bounty entry. The program writes one line an AI coding agent
says right before it breaks production.

## How it works

`main.py` holds the entry line as a constant. On run, it resolves the
output directory from the `MAKEFUN_OUTPUT_DIR` environment variable,
falling back to `/output` when the variable is unset or empty. It creates
that directory if needed and writes the line to `entry.txt` inside it,
encoded as UTF-8 with no trailing newline.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
