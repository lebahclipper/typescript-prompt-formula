#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is the text a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in a single pass. It is kept as one
constant string so the output is fully deterministic.
"""

FORMULA_SECTIONS = [
    # Role + what to build, with placeholders so it adapts to any project.
    "You are a senior TypeScript engineer. Build [APP] - [PURPOSE in one line] - "
    "for [USER] who needs [3-STEP FLOW]. Stack: [STACK, e.g. Node 22, strict TS].",
    # Concrete, non-negotiable engineering constraints.
    "Hard rules: strict mode on; no any, no unknown casts, no @ts-ignore or "
    "@ts-expect-error; every function typed incl. returns; errors as typed Result "
    "or throw with a user-safe message - never a silent catch; no console.log in "
    "prod code; no TODOs; fix the root cause, never weaken a type to make it compile.",
    # Deliverables + the verification loop with proof before "shipped".
    "Deliver [FILES] plus tests for [CASES: happy path, edge, failure]. Verify "
    "before calling it shipped: run npm run build, npm run lint, npm test - all "
    "must pass with zero warnings. If anything fails, paste the output, fix, "
    "re-run. Proof: list each check and its result, then write SHIPPED only when "
    "all are green.",
    # Short variant so the same formula scales down without dropping the gates.
    "Variants: [SCOPE=MVP|FULL] - MVP keeps 3 core tests; typing and gates never drop.",
]

FORMULA = " ".join(FORMULA_SECTIONS)


def main():
    import os

    text = " ".join(" ".join(part.split()) for part in FORMULA_SECTIONS)
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"formula out of gate: {len(text)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
