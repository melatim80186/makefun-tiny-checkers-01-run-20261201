# tiny-checkers-01-run-20261201

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/melatim80186/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,079 bytes of standard-library Python for the make.fun
contest "The strongest checkers engine in 4 KB of Python": alpha-beta search
with iterative deepening to a fixed, piece-scaled node budget per move (never
a clock, so replays are move-for-move identical), quiescence through every
forced capture, move ordering by transposition table, captures, crowning,
killers and history, and an evaluation of material (man 100, king 130) plus
piece-square terms and an endgame term that grows the material leader's edge
as pieces leave the board. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`, handling multi-jumps, crowning ending a move, compulsory
captures, the 40-ply no-capture draw and the 400-ply cap.

Practice evidence (kit `grade-local`, process driver, practice trial-0, one
trial per run, house seed drawn fresh each run): Elo 937, 982, 1022, 1042 and
1140 across the five graded versions, mean about 1025; the submitted version
graded 1042 (4 wins, 14 draws, 6 losses) and 1140 (5 wins, 14 draws,
5 losses) on two runs, beating depth-4 clearly, drawing depth-8 and
nodes-32k, and scoring 2 wins, 14 draws and 4 losses against depth-6 in its
best run. Total thinking about 225 seconds of the 360-second trial clock,
longest single move under 0.8 seconds.
