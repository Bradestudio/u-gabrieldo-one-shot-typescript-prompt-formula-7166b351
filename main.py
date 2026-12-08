"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.

Python 3.13, standard library only. No network, no clock, no file reads
outside this repository. Deterministic: the same output every run.
"""

import os

# Why the formula is shaped this way:
# - The three [BRACKET] slots ([APP], [ONE-LINE GOAL], [STACK]) are the
#   only things the caller fills in, so one prompt works for a CLI, a web
#   app or a library without rewriting the rules.
# - The four non-negotiables are ordered by failure cost: loose types hide
#   bugs at compile time, swallowed errors hide them at runtime, untested
#   branches hide them in production, and a skipped gate lets all three
#   ship. The gate is therefore the last rule and the hardest to satisfy.
# - "Verify before you call it shipped" is the anti-hallucination clause:
#   the model must show commands and their passing output, not assert
#   success from memory. Ambiguity defaults to the safest reading so a
#   vague requirement can never silently weaken a rule above it.

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP] \u2014 [ONE-LINE GOAL] "
    "\u2014 using [STACK]. Non-negotiable: 1) Strict types: tsconfig strict on. "
    "Never any, as, !, @ts-ignore or eslint-disable. Validate unknown input "
    "at the boundary (zod or hand-written guards) and type it after. "
    "2) Errors are values: every failure returns a typed Result or throws a "
    "named Error; no empty catch, no swallowed errors, no internals in "
    "user-facing messages. 3) Tests: unit tests for every branch and edge "
    "case, one integration test per user flow; no test, no feature. "
    "4) Gate: npm run build, tsc --noEmit, eslint and the full test suite "
    "must pass with zero warnings before you stop \u2014 fix the cause, never "
    "weaken the check. Verify before you call it shipped: run the app "
    "end-to-end, list every check you ran, paste the exact commands and "
    "their passing output. If a requirement is ambiguous, choose the safest "
    "reading and say so. Variants: same formula for a CLI, web app or "
    "library \u2014 only [STACK] changes."
)


def main() -> None:
    text = ENTRY
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
