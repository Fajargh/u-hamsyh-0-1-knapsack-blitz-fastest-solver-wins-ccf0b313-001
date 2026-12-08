"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads one batch of cases from /input/<id>.in and writes one optimal total
value per case to /output/<id>.out. Standard input is closed and standard
output is not read, so all I/O goes through those two files.

For every case the cheapest exact method is chosen:
  * all usable items fit in the capacity -> their total value
  * DP over capacities when n * W is small
  * DP over values when n * total value is small
  * meet in the middle when n <= 30
  * Pareto-frontier DP as a fallback for anything else
"""

import os
from bisect import bisect_right

CAP = 2000000


def _cap_dp(items, W):
    """0/1 knapsack DP over capacities; items sorted by ascending weight.

    dp[c] is the best value with total weight at most c. Only capacities
    up to the running total weight are touched: before an item is applied,
    the capacities the earlier items could not reach yet are filled with
    the best value so far, which is exactly what those capacities mean.
    """
    dp = [0] * (W + 1)
    cur = 0
    for wt, v in items:
        old = cur
        cur += wt
        if cur > W:
            cur = W
        if cur > old:
            dp[old + 1:cur + 1] = [dp[old]] * (cur - old)
        hi = cur + 1
        dp[wt:hi] = [a if a >= b + v else b + v
                     for a, b in zip(dp[wt:hi], dp[:hi - wt])]
    # cur is the heaviest weight any subset can reach; dp is non-decreasing
    # up to there, so dp[cur] is the best value overall (dp[W] is only
    # written when cur reaches W).
    return dp[cur]


def _val_dp(items, W, total_v):
    """DP over values; items sorted by ascending value.

    dp[v] is the least weight achieving total value v (or a huge number
    when v is unreachable). The answer is the largest v with dp[v] <= W.
    """
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    cur = 0
    for wt, v in items:
        cur += v
        if cur > total_v:
            cur = total_v
        hi = cur + 1
        dp[v:hi] = [a if a <= b + wt else b + wt
                    for a, b in zip(dp[v:hi], dp[:hi - v])]
    ok = [v for v, w in enumerate(dp) if w <= W]
    return ok[-1]


def _subsets(part, W):
    """All (weight, value) pairs of subsets of part that fit in W."""
    subs = [(0, 0)]
    for wt, v in part:
        subs += [(w + wt, val + v) for w, val in subs if w + wt <= W]
    return subs


def _prune(pairs):
    """Keep the non-dominated pairs of a weight-sorted list.

    Returns parallel lists ws (non-decreasing weights) and vs (strictly
    increasing values), so vs[i] is the best value of any pair weighing
    at most ws[i].
    """
    ws = []
    vs = []
    best = -1
    for w, v in pairs:
        if v > best:
            if ws and ws[-1] == w:
                vs[-1] = v
            else:
                ws.append(w)
                vs.append(v)
            best = v
    return ws, vs


def _mitm(items, W):
    """Meet in the middle for at most 30 items."""
    half = len(items) // 2
    left = _subsets(items[:half], W)
    left.sort()
    ws, vs = _prune(left)
    ans = 0
    for w, v in _subsets(items[half:], W):
        i = bisect_right(ws, W - w) - 1
        tot = v + vs[i]
        if tot > ans:
            ans = tot
    return ans


def _frontier(items, W):
    """Pareto-frontier DP: keep only (weight, value) pairs no other beats."""
    pairs = [(0, 0)]
    for wt, v in items:
        new = [(w + wt, val + v) for w, val in pairs if w + wt <= W]
        merged = sorted(pairs + new)
        pruned = []
        best = -1
        for w, val in merged:
            if val > best:
                if pruned and pruned[-1][0] == w:
                    pruned[-1] = (w, val)
                else:
                    pruned.append((w, val))
                best = val
        pairs = pruned
    return pairs[-1][1]


def solve_case(items, W, total_w, total_v):
    """Best total value for one case; items are usable with value > 0."""
    n = len(items)
    if n == 0:
        return 0
    if total_w <= W:
        return total_v
    nw = n * W
    nv = n * total_v
    if nw <= CAP and nw <= nv:
        items.sort()
        return _cap_dp(items, W)
    if nv <= CAP:
        items.sort(key=lambda t: t[1])
        return _val_dp(items, W, total_v)
    if n <= 30:
        return _mitm(items, W)
    if nw <= CAP:
        items.sort()
        return _cap_dp(items, W)
    items.sort()
    return _frontier(items, W)


def main():
    names = os.listdir("/input")
    fname = None
    for nm in names:
        if nm.endswith(".in"):
            fname = nm
            break
    if fname is None:
        fname = names[0]
    with open("/input/" + fname, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 1
    out = []
    for _ in range(nums[0]):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        tw = 0
        tv = 0
        for _ in range(n):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v:
                items.append((w, v))
                tw += w
                tv += v
        out.append(str(solve_case(items, W, tw, tv)))
    cid = fname[:-3] if fname.endswith(".in") else fname
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
