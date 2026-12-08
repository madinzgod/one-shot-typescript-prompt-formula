#!/usr/bin/env python3
"""Entry for make.fun's "One-Shot TypeScript Prompt Formula" bounty.

Writes one reusable prompt formula (max 1000 chars) that a developer can
hand an AI coding agent to ship a clean TypeScript app in one pass, to
/output/entry.txt.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build {APP}: {FEATURES}, on {STACK}. "
    "First list your assumptions and module plan in five lines; then build. "
    "Non-negotiable rules: "
    "(1) strict mode on; zero any, zero @ts-ignore, no non-null assertion without a guard - "
    "model unknown data as discriminated unions, validated at the boundary with zod. "
    "(2) Failures are explicit: typed Result returns or typed thrown errors; "
    "no swallowed catches, no console.log as error handling. "
    "(3) Tests first: vitest, per module contract, unhappy paths included. "
    "(4) Small pure functions, one job each; no file over 200 lines; no new dependency "
    "without a one-line reason; no TODOs or placeholder code in the delivery. "
    "VERIFY BEFORE CALLING IT DONE: re-read every file against the rules, then run "
    "tsc --noEmit, eslint, vitest and the production build, pasting the real output of "
    "each. If any is red, fix and rerun - never describe success you have not seen. "
    "Deliver: file tree, code, and the four outputs as proof."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
