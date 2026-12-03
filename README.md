# tiny-checkers-01

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ustobystyle/tiny-checkers-01/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ustobystyle/tiny-checkers-01/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A 4KB checkers engine in a single `main.py`, built for the
[make.fun](https://make.fun/c/tiny-checkers-01-run-20261201) tiny-checkers
bounty. Python 3.13, standard library only, no network calls.

Alpha-beta search with quiescence through all forced captures, a
transposition table, killer moves and PVS, iterative deepening on a fixed
node budget (deeper in the endgame), and a piece-square evaluation. The
search is deterministic: fixed node budgets, never the clock.
