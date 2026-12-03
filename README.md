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

The design is a bitboard engine built around principal variation search,
backed by a full transposition table so positions already seen are reused
instead of recomputed. Move ordering leans on a history heuristic and puts
captures first, which keeps the search narrow where it matters. Everything
is deterministic within a fixed node budget per move — the same position
always gets the same answer — and the whole engine is standard library only,
a single file of 4092 bytes.

Practice evidence (kit `grade-local`, process driver, practice trials, one
trial per run, house seed drawn fresh each run): the submitted version graded
Elo 981 on trial-0 (3 wins, 14 draws, 7 losses) and 989 on trial-1 (4 wins,
14 draws, 6 losses); earlier builds of the same engine graded 937, 982,
1022, 1042 and 1140 on trial-0, mean about 1010 across all seven local
grades. It beats depth-4 clearly, draws depth-8 and nodes-32k, and its best
single trial against depth-6 was 5 wins, 10 draws, 1 loss. Total thinking
196-252 seconds of the 360-second trial clock, longest single move under
1.6 seconds.

## Practice results (v2)

The v2 engine measured Elo 1061 on trial-0 and Elo 1030 on trial-1, a mean
of 1045.5 across the two trials. That is about 60 Elo above the v1 engine
on the same trials, and neither trial lost a game on time. The gain is real
but modest: v2 still sits well below the paid bar, so this is an incremental
improvement over v1 rather than a leap toward the top of the board.
