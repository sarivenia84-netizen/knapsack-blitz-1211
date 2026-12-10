#!/usr/bin/env python3
"""make.fun entry: u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313
Exact 0/1 knapsack solver for make.fun bounty, method selection per case,
Python 3.13 stdlib only.
"""

import os
import glob


def solve_knapsack(capacity, items):
    """Solve 0/1 knapsack for one case.

    Items are (weight, value) tuples already filtered to those with weight <= capacity.
    Returns the maximum total value.
    """
    n = len(items)
    if n == 0:
        return 0

    total_weight = sum(w for w, _ in items)
    if total_weight <= capacity:
        return sum(v for _, v in items)

    total_value = sum(v for _, v in items)

    # Method 1: capacity DP when n*W <= 2,000,000
    if n * capacity <= 2_000_000:
        dp = [0] * (capacity + 1)
        for w, v in items:
            tail = dp[w:]
            dp[w:] = list(map(max, tail, map(v.__add__, dp)))
        return dp[capacity]

    # Method 2: value DP when n*sum(values) <= 2,000,000
    if n * total_value <= 2_000_000:
        INF = capacity + 1
        mw = [INF] * (total_value + 1)
        mw[0] = 0
        for w, v in items:
            # update mw[v:] with elementwise min of mw[v:] and (mw shifted by v) + w
            # mw[v:] = [min(mw[v:][i], mw[i] + w) for i in range(len(mw)-v)]
            # Fast pure Python: mw[v:] = list(map(min, mw[v:], map(lambda x: x + w, mw)))
            # But we need mw shifted by v: mw2 = [mw[i] for i in range(v, total_value+1)] basically mw shifted
            # Proper: for i from total_value down to v: mw[i] = min(mw[i], mw[i-v] + w)
            # Using slice approach: mw[v:] = list(map(min, mw[v:], [(mw[i-v] if i-v >= 0 else INF) + w for i in range(v, total_value+1)]))
            # Let's do the standard loop but in efficient Python
            for i in range(total_value, v - 1, -1):
                if mw[i - v] + w < mw[i]:
                    mw[i] = mw[i - v] + w
        # largest v with mw[v] <= capacity
        ans = 0
        for v in range(total_value, -1, -1):
            if mw[v] <= capacity:
                ans = v
                break
        return ans

    # Method 3: meet in the middle when n <= 30
    # Split items into two halves
    mid = n // 2
    left_items = items[:mid]
    right_items = items[mid:]

    # Enumerate all subsets of left half by iterative doubling
    left_opts = [(0, 0)]
    for w, v in left_items:
        left_opts = left_opts + [(ow + w, ov + v) for ow, ov in left_opts]

    # Enumerate all subsets of right half
    right_opts = [(0, 0)]
    for w, v in right_items:
        right_opts = right_opts + [(ow + w, ov + v) for ow, ov in right_opts]

    # Pareto-prune right half: sort by weight, keep strictly rising value
    right_opts.sort(key=lambda x: (x[0], -x[1]))
    pruned_weights = []
    pruned_values = []
    best_value = -1
    for w, v in right_opts:
        if v > best_value:
            best_value = v
            pruned_weights.append(w)
            pruned_values.append(v)

    import bisect

    # For each left subset, binary-search best right subset that fits
    ans = 0
    for lw, lv in left_opts:
        if lw > capacity:
            continue
        remaining = capacity - lw
        # bisect_right on pruned_weights by remaining
        idx = bisect.bisect_right(pruned_weights, remaining) - 1
        if idx >= 0:
            val = lv + pruned_values[idx]
            if val > ans:
                ans = val
    return ans


def main():
    # Read all input from /input/*.in
    input_files = sorted(glob.glob("/input/*.in"))
    if not input_files:
        return

    for inp_file in input_files:
        basename = os.path.basename(inp_file)
        entry_id = os.path.splitext(basename)[0]

        with open(inp_file, "r") as f:
            data = f.read()

        # Parse all integer tokens
        tokens = data.split()
        if not tokens:
            continue

        T = int(tokens[0])
        pos = 1
        answers = []

        for _ in range(T):
            N = int(tokens[pos])
            W = int(tokens[pos + 1])
            pos += 2

            items = []
            for _ in range(N):
                w = int(tokens[pos])
                v = int(tokens[pos + 1])
                pos += 2
                if w <= W:
                    items.append((w, v))

            result = solve_knapsack(W, items)
            answers.append(str(result))

        # Write output
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_file = os.path.join(out_dir, f"{entry_id}.out")
        with open(out_file, "w") as f:
            f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()