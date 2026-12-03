# Tiny Checkers — 4 KB Python checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kedhan/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kedhan/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python 3.13,
entered in [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on [make.fun](https://make.fun/r/b7ptf3wv).

`main.py` is the whole engine: alpha-beta search to a fixed node budget with
capture quiescence, capture-first move ordering, and a material + piece-square
+ mobility evaluation. It talks to the trial env at `$MAKEFUN_ENV_URL` and
searches to a fixed node count, never to a clock.
