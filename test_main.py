import itertools, random, subprocess, sys, time
sys.path.insert(0, '.')
from main import solve_one

def brute(U, masks):
    full = (1 << U) - 1
    for r in range(len(masks) + 1):
        for c in itertools.combinations(masks, r):
            u = 0
            for m in c: u |= m
            if u == full: return r
    return -1

rng = random.Random(20261224)
for trial in range(600):
    U = rng.randint(1, 12); M = rng.randint(1, 16)
    masks = []
    for _ in range(M):
        m = 0
        for e in range(U):
            if rng.random() < rng.choice([0.15, 0.3, 0.5]): m |= 1 << e
        masks.append(m)
    a, b = solve_one(U, masks), brute(U, masks)
    assert a == b, (U, masks, a, b)
print('brute-force agreement: 600 random cases OK')

# edge cases
assert solve_one(1, [1]) == 1
assert solve_one(3, [0b111]) == 1
assert solve_one(3, [0b011, 0b110]) == 2
assert solve_one(3, [0b011]) == -1
assert solve_one(40, [(1 << 40) - 1]) == 1
print('edge cases OK')
