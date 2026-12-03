# Tiny Checkers — 4 KB engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201) [![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jekojek/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard) [![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jekojek/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun. Built with [make.fun](https://make.fun) — referral code `xesesfrd`.

Alpha-beta + iterative deepening on a fixed 30,000-node budget (no clock, deterministic), transposition table, killer + history ordering, captures-only quiescence, and a piece-square evaluation (man 100 / king 130, advancement, centre, back-rank, and a trade term that grows the material lead as pieces come off). Compulsory captures, multi-jumps, crowning ends the move, and the 40-ply no-capture draw modelled in the search.

Practice board (48 games, trials 0+1): ~1,219 Elo on the house ladder — around the depth-8 / nodes-32k levels, well above the depth-6 level. Trial clock used ~150 s of 360 s; longest single move ~0.3 s of 10 s.

## Run it

Set `MAKEFUN_ENV_URL` to the env and run `python3 main.py`. It plays the trial (up to 24 games) and exits.
