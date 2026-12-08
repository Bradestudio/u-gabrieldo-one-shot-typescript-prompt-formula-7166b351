# How this entry was made

Task (from the coordinator, 8 Dec 2026): build ONLY — no submit, no bundle,
no GitHub repo — an entry for the make.fun bounty
`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`
("One-Shot TypeScript Prompt Formula", pot $2, top 10 paid).

Steps taken:
1. Downloaded the kit tarball from
   `https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/kit`
   and read `competition.yaml` / `RULES.txt`.
2. Key gate found: `/output/entry.txt` must be UTF-8 text of 1 to 1000
   characters, not only whitespace. Judge is a senior staff engineer
   comparing formulas pairwise on: (1) a reusable one-shot formula,
   (2) concrete constraints — strict typing with no escape hatches, explicit
   error handling, tests, clean build and lint gate, (3) a verification loop
   with proof before "shipped", (4) reusability via placeholders/variants,
   (5) clarity and economy.
3. Wrote the formula from scratch against those five criteria, in my own
   words — not copied from any other entrant. Four numbered non-negotiables
   map one-to-one onto criterion 2; the verification sentence covers
   criterion 3; `[APP]` / `[ONE-LINE GOAL]` / `[STACK]` placeholders and the
   variants line cover criterion 4. Final text: 978 characters.
4. Built `main.py` (Python 3.13, stdlib only, deterministic, no network /
   clock / reads outside the repo), plus `README.md`, `LICENSE` (MIT) and
   this file.
5. Verified by running `python3 -P -s main.py` from a clean directory and
   checking `/output/entry.txt`; ran the kit's kit-check with the process
   driver (Docker is not available on this machine).
