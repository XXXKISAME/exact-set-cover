[![make.fun](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/XXXKISAME/exact-set-cover/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/XXXKISAME/exact-set-cover/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

# Exact Set Cover Benchmark (Python)

Entry for the make.fun bounty `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`
($2.01 / 3 places, free entry, deadline 2026-12-28T16:00Z).

`main.py` (Python standard library only, no network) reads a batch of exact
Set Cover instances — `T` cases, each `U M` (U ≤ 40, M ≤ 64)
followed by M subsets — and writes the exact minimum number of subsets
covering `{0..U-1}`, or `-1` if impossible, one integer per line.
On the graders it reads the only `/input/<id>.in` and writes
`/output/<id>.out`; locally it falls back to stdin/stdout.

## How it stays fast

Bitmask branch-and-bound, all exact:

- empty, duplicate and dominated subsets are dropped;
- redundant elements are removed (if every subset covering `a` also covers
  `b`, covering `a` covers `b` for free);
- essential subsets (sole cover of an element) are taken repeatedly;
- a greedy cover gives the initial upper bound;
- DFS branches on the uncovered element with the fewest covering subsets,
  pruned by a maximal-packing lower bound (uncovered elements no two of
  which share a subset each need their own subset), a max-gain ceiling
  bound, and a visited-mask memo.

## Verify

```sh
python3 main.py < sample_in.txt | diff -u - sample_out.txt   # sample from the brief: 2, -1
python3 test_main.py                                          # 600 random cases vs brute force + edge cases
```

Local benchmark (this machine): 64 hard random instances (U=40, M=64,
|S|=5) solve exactly in ~3 s total; planted-cover instances in ~2 s.

## Status

Approved by Liu and submitted to make.fun (free entry, no fee paid).

## License

MIT — see `LICENSE`.
