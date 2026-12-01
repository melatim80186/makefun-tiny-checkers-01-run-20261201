# tiny-checkers-01-run-20261201

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,090 bytes of standard-library Python for the make.fun
contest "The strongest checkers engine in 4 KB of Python": bitboard
principal-variation search with iterative deepening to a fixed node budget
per move (6,000 + 900 per piece on the board, never a clock, so replays are
move-for-move identical), quiescence through every forced capture, move
ordering by transposition table, captures, killers and history, and an
evaluation of material (man 100, king 300) plus advancement, centre,
back-rank, tempo and mobility. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`, handling multi-jumps, crowning ending a move, compulsory
captures, the 40-ply no-capture draw and the 400-ply cap.

Practice evidence (kit `grade-local`, process driver, two practice trials):
this version graded Elo 820 on trial-0 (7 wins, 11 draws, 6 losses) and
1028 on trial-1 (7 wins, 9 draws, 8 losses), mean 924 — below the v2 build
(1061 / 1030, mean 1045.5), which remains the strongest local version. The
submitted v1 graded Elo 1080 live (rank 2,100/5,271). The paid bar is rank-10
Elo 1290. Total thinking well inside the 360-second trial clock, no timeouts.
