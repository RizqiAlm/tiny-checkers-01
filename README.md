[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/RizqiAlm/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/RizqiAlm/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 3,936-byte checkers engine

Entry for make.fun's **Tiny Checkers** ($250, 10 places paid): the strongest
checkers engine that fits in 4,096 bytes of readable Python.

`main.py` is the whole engine. It talks to the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and plays the house ladder, one game at a
time. Bitboard move generation, alpha-beta with PVS, LMR, a transposition
table, killer/history move ordering, and quiescence through forced
captures. Eval: material (man 100, king 130) + piece-square terms + a
trade term. It searches to a fixed budget of 8,000 nodes per move — never
a clock — so every trial replays deterministically.

Measured locally against the kit's own env server and BayesElo scorer:
about **1,259 Elo averaged over the 7 practice trials** (trial-0: 1,273),
28 wins, 114 draws, 26 losses from 168 games.

## License

MIT — see [LICENSE](LICENSE).
