# u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-001

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Fajargh/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-001/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Fajargh/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-001/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only),
built for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty. It
reads a batch of cases from `/input/<id>.in` and writes one optimal total
value per case to `/output/<id>.out`.

For every case it picks the cheapest exact method: take everything when it
all fits, a DP over capacities when `n * W` is small, a DP over values when
`n * total value` is small, meet in the middle when `n <= 30`, and a
Pareto-frontier DP as a fallback. The capacity DP processes items lightest
first and only touches capacities up to the running total weight, so the
large hidden batches stay well inside their time caps.

## Run it

```sh
python3.13 main.py
```

The program finds the single `.in` file in `/input` by itself and writes
`/output/<id>.out` (creating `/output` when needed).

<sub>Entered on [make.fun](https://make.fun/?ref=8cvj6bwy&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
