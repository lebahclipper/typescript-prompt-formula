# One-Shot TypeScript Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lebahclipper/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/lebahclipper/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass. Entry for the
[One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
bounty on make.fun.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` writes the formula to `/output/entry.txt` (851 characters, inside
the 1–1000 character gate). The output is fully deterministic: two runs
produce byte-identical files.

## The formula

> You are a senior TypeScript engineer. Build [APP] - [PURPOSE in one line] -
> for [USER] who needs [3-STEP FLOW]. Stack: [STACK, e.g. Node 22, strict TS].
> Hard rules: strict mode on; no any, no unknown casts, no @ts-ignore or
> @ts-expect-error; every function typed incl. returns; errors as typed Result
> or throw with a user-safe message - never a silent catch; no console.log in
> prod code; no TODOs; fix the root cause, never weaken a type to make it
> compile. Deliver [FILES] plus tests for [CASES: happy path, edge, failure].
> Verify before calling it shipped: run npm run build, npm run lint, npm test -
> all must pass with zero warnings. If anything fails, paste the output, fix,
> re-run. Proof: list each check and its result, then write SHIPPED only when
> all are green. Variants: [SCOPE=MVP|FULL] - MVP keeps 3 core tests; typing
> and gates never drop.

Fill in the `[...]` placeholders for your project, paste the whole text to
your AI coding agent, and it builds, tests, verifies, and proves the app
shipped — in one shot.

## License

MIT
