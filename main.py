#!/usr/bin/env python3
"""Exact minimum set cover, least CPU.

Input:  T, then per case: U M, then M lines "k e1 ... ek".
Output: minimum number of subsets covering {0..U-1}, or -1, one per line.

Method: bitmask branch-and-bound.
  * drop empty / duplicate / dominated subsets,
  * take essential subsets (sole cover of some element) repeatedly,
  * greedy upper bound, then DFS branching on the uncovered element with
    the fewest covering subsets, pruned by a maximal-packing lower bound
    (uncovered elements no two of which share a subset each need their own
    subset), a max-gain ceiling bound, and a visited-mask memo.
Standard library only, no network, deterministic.
"""
import sys
sys.setrecursionlimit(10000)


def solve_one(U, masks):
    full = (1 << U) - 1
    masks = [m for m in set(masks) if m]
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # dominated subsets: m is useless if another subset contains it
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if not any(m | k == k for k in kept):
            kept.append(m)
    masks = kept

    # redundant elements: if every subset covering a also covers b,
    # covering a automatically covers b, so b can leave the universe
    while True:
        elem_sets0 = [set() for _ in range(U)]
        for i, m in enumerate(masks):
            mm = m
            while mm:
                b = mm & -mm
                elem_sets0[b.bit_length() - 1].add(i)
                mm ^= b
        drop = 0
        alive = [e for e in range(U) if elem_sets0[e]]
        for b in alive:
            if any(a != b and elem_sets0[a] <= elem_sets0[b]
                   and (elem_sets0[a] < elem_sets0[b] or a < b) for a in alive):
                drop |= 1 << b
        if not drop:
            break
        full &= ~drop
        masks = [m & ~drop for m in masks]
        masks = [m for m in set(masks) if m]
        masks.sort(key=lambda m: -m.bit_count())
        kept = []
        for m in masks:
            if not any(m | k == k for k in kept):
                kept.append(m)
        masks = kept

    forced = 0
    uncovered = full
    # essential subsets, repeatedly
    while uncovered:
        cover_count = [0] * U
        sole = [-1] * U
        for i, m in enumerate(masks):
            mm = m & uncovered
            while mm:
                b = mm & -mm
                e = b.bit_length() - 1
                cover_count[e] += 1
                sole[e] = i
                mm ^= b
        take = {sole[e] for e in range(U)
                if (uncovered >> e) & 1 and cover_count[e] == 1}
        if not take:
            break
        for i in take:
            uncovered &= ~masks[i]
            forced += 1
        masks = [m for i, m in enumerate(masks) if i not in take and m & uncovered]
        if not uncovered:
            return forced
    if not uncovered:
        return forced

    # greedy upper bound
    u, greedy = uncovered, 0
    while u:
        best = max(masks, key=lambda m: (m & u).bit_count())
        u &= ~best
        greedy += 1
    best = [greedy]          # best additional subsets for `uncovered`
    max_gain = max(m.bit_count() for m in masks)

    # element -> subsets covering it; element -> neighbours sharing a subset
    elem_sets = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            elem_sets[b.bit_length() - 1].append(i)
            mm ^= b
    neighbour = [0] * U
    for e in range(U):
        nb = 0
        for i in elem_sets[e]:
            nb |= masks[i]
        neighbour[e] = nb

    memo = {}

    def dfs(u, depth):
        if not u:
            if depth < best[0]:
                best[0] = depth
            return
        # ceiling bound
        if depth + -(-u.bit_count() // max_gain) >= best[0]:
            return
        # maximal packing bound
        pack, rest = 0, u
        while rest:
            b = rest & -rest
            pack += 1
            if depth + pack >= best[0]:
                return
            rest &= ~neighbour[b.bit_length() - 1]
        seen = memo.get(u)
        if seen is not None and seen <= depth:
            return
        memo[u] = depth
        # branch on uncovered element with fewest covering subsets
        branch, branch_sets = None, None
        uu = u
        while uu:
            b = uu & -uu
            e = b.bit_length() - 1
            cand = [i for i in elem_sets[e] if masks[i] & u]
            if branch_sets is None or len(cand) < len(branch_sets):
                branch, branch_sets = e, cand
                if len(cand) <= 2:
                    break
            uu ^= b
        branch_sets.sort(key=lambda i: -(masks[i] & u).bit_count())
        for i in branch_sets:
            dfs(u & ~masks[i], depth + 1)

    dfs(uncovered, 0)
    return forced + best[0]


def main():
    # Graders: read the only /input/<id>.in, write /output/<id>.out.
    # Locally (no /input file) fall back to stdin/stdout for the sample check.
    import os
    in_path = out_path = None
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        in_path = os.path.join("/input", names[0])
        out_path = os.path.join("/output", names[0][:-3] + ".out")
        with open(in_path, "rb") as f:
            raw = f.read()
    else:
        raw = sys.stdin.buffer.read()
    data = list(map(int, raw.split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it, 0)
            m = 0
            for _ in range(k):
                m |= 1 << next(it)
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    text = "\n".join(out) + ("\n" if out else "")
    if out_path:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
