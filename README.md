# tiny-checkers-01-run-20261201

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,090 bytes of standard-library Python for the make.fun
contest "The strongest checkers engine in 4 KB of Python": bitboard
negamax principal-variation search with null-move pruning (quiet positions
only, depth >= 3, R = 2, eval >= beta + 80), late-move reductions,
iterative deepening to a fixed node budget per move (7,000 + 1,000 per piece
on the board, never a clock, so replays are move-for-move identical),
capture-only quiescence, a full transposition table, killer moves, and a
cheap bit-operations-only evaluation of material (man 100, king 300) plus
tiered advancement, centre and tempo — no move generation inside the eval.
It plays the house ladder through the env at `MAKEFUN_ENV_URL`, handling
multi-jumps, crowning ending a move, compulsory captures, the 40-ply
no-capture draw and the 400-ply cap.

Practice evidence (kit `grade-local`, process driver, two practice trials):
this version graded Elo 1024 on trial-0 (4 wins, 14 draws, 6 losses) and
983 on trial-1 (6 wins, 12 draws, 6 losses), mean 1003.5 — below the v2
build (1061 / 1030, mean 1045.5), which remains the strongest local
version. The null-move pruning and cheap eval did not beat v2's
mobility-based evaluation and history ordering. The submitted v1 graded
Elo 1080 live (rank 2,100/5,271). The paid bar is rank-10 Elo 1290. Trial
times 302.0 s and 311.3 s, well inside the 360-second trial clock, no
timeouts. L1 regrade reproduced byte for byte.
