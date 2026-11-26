# AGENT.md — The Comment Above the Code entry

## What this is
A make.fun program entry for competition `u-mfnakmal-the-comment-above-the-code-35e38026`
("The Comment Above the Code"). The program writes exactly one line — the
comment a developer left above fragile production code, funny because it is
true — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

The line: `// The migration script below pays everyone twice if it runs twice. It ran twice. Payroll called it a bonus.`
(108 characters, single line, no trailing newline.)

## Run
```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
Pure Python 3 standard library only (`os` import). No network, no secrets,
no environment-driven content: the entry text is a fixed string in `main.py`,
guarded by an assert that it is one line of 1–200 characters.

## Files
- `main.py` — the entry program.
- `README.md` — description + run instructions.
- `LICENSE` — MIT.
- `.makefun/owner.json` — owner wallet (Solana).
