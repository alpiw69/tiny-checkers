# Tiny Checkers — strongest checkers engine in 4 KB of Python

Entry for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
($250, 10 paid places, deadline 8 Dec 2026 11:00 WIB).

## Files

- `main.py` — the whole engine, **4,011 bytes** (limit 4,096). Python 3
  stdlib only. Written once, never edited afterwards.
- `README.md` — this file. `LICENSE` — MIT.

Repo total is under the 8,192-byte limit; no file is over 4,096 bytes.

## How it plays

- **Board:** 32 dark squares; `0` empty, `1` black man, `2` black king,
  `3` white man, `4` white king. Precomputed step/jump tables.
- **Rules:** English draughts as the house env plays it. Captures are
  compulsory, multi-jumps continue with the same piece, crowning ends the
  move, kings step one square diagonally. 40 quiet plies is a draw.
- **Search:** negamax alpha-beta with principal-variation search, iterative
  deepening under a **fixed node budget of 20,000 nodes per move** (never a
  wall clock, so play is fully deterministic), depth capped at 63.
  Transposition table (up to 500k entries) keyed by board + side + quiet
  plies, with EXACT / LOWER / UPPER flags and best move for ordering.
  Capture-only quiescence (no stand-pat while a capture exists). A single
  legal move is played at once.
- **Evaluation (side to move):** man 100, king 250; man piece-square table
  (advance + centre + back-rank bonus, mirrored for White); king
  centralisation; mobility +5 per mobile-piece difference; a trade term
  that grows as pieces leave; +4 tempo. Mate scores are ply-adjusted and
  never stored in the table.
- **Protocol:** talks to the env at `$MAKEFUN_ENV_URL` (`POST /game`,
  `POST /move`), one JSON object per route, as the kit specifies.

## Local results (practice trial-0, kit ballots)

| trial | result | perf. Elo* | thinking |
|---|---|---|---|
| prototype, 20k nodes | 3W 14D 7L | ~1159 | 294 s / 360 s |
| this file, 20k nodes | 5W 14D 5L | ~1131 | 282 s / 360 s |

\*Logistic fit vs ladder ratings (draws 0.5, 16 Elo first-move edge).
An earlier run lost a game on time to a runaway endgame search; the depth
cap in the final file fixes it (full 172-move replay of that game: slowest
move 0.40 s; last trial finished all 24 games, max move 0.49 s).

It typically reaches depth 7–9 in the middlegame, around the house
baseline's fixed depth 7. Whether it beats the baseline is decided by the
official 7-instance final.

## Checks run on the final file

- Unit tests: start position (7 moves), compulsory capture, multi-jump
  `c3e5g7`, crowning ends the jump, king moves/jumps, no-move detection,
  evaluation symmetry, position/move parsing — all pass.
- Cross-check: PVS + transposition-table search agrees with a plain
  full-window alpha-beta (no TT, no PVS) on move and score at depths 3–4.
- Determinism: same trial twice from a clean state gives the same move
  lists (see `SUBMIT.md`).
- Black-box: graded locally with the kit CLI
  (`grade-local --driver process`) against the real env server.

Built for @alpiw69.
