# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bradestudio/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bradestudio/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty
`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`.

## What it is

A small program (`main.py`, Python 3.13, standard library only) that writes
a reusable prompt formula to `/output/entry.txt`. The formula is the text a
developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript
app in a single pass.

The formula sets the agent's role (senior TypeScript engineer), spells out
four non-negotiable constraints — strict typing with no escape hatches,
errors as typed values, tests for every branch and flow, and a build + lint
+ test gate that must pass with zero warnings — then tells the agent how to
verify its own work and what proof it must show (exact commands and their
passing output) before calling the app shipped. Placeholders `[APP]`,
`[ONE-LINE GOAL]` and `[STACK]` plus a one-line variants note keep it
adaptable to any project: CLI, web app or library.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt (978 characters)
```

## License

MIT — see `LICENSE`.
