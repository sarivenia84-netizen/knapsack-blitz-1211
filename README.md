[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/sarivenia84-netizen/knapsack-blitz-1211/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/sarivenia84-netizen/knapsack-blitz-1211/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# make.fun knapsack solver

Exact 0/1 knapsack solver for the make.fun bounty competition. Reads a single
`<id>.in` file from `/input` containing batches of knapsack cases and writes
answers to `/output/<id>.out`.

`main.py` implements a Python 3.13 stdlib-only exact algorithm that picks the
cheapest exact method per case by estimated work:

1. **Capacity DP** when `n*W <= 2,000,000`: dp over capacities 0..W, dp[x] = best
   value with weight <= x. Fast pure Python: `tail = dp[w:]; dp[w:] =
   list(map(max, tail, map(v.__add__, dp)))`.

2. **Value DP** when `n*sum(values) <= 2,000,000`: mw[v] = minimum weight to
   reach total value exactly v; answer the largest v with mw[v] <= W.

3. **Meet-in-the-middle** when `n <= 30`: split usable items into two halves,
   enumerate all subsets of each half by iterative doubling, Pareto-prune the
   second half, then for each first-half subset binary-search the best fitting
   second-half subset.

Per case: first drop items heavier than W. If no usable items, answer 0. If
usable items' total weight <= W, answer their total value (everything fits).