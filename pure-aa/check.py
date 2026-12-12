"""Replay the phase tests without the historical scoring or factor labels."""
from pathlib import Path
import json
from engine import L, B, K, levels, sensor, adaptive, gen, pair, points, sig, candidates, resolve

if not __debug__:
    raise RuntimeError("Run without -O")
inputs = json.loads(Path(__file__).with_name('inputs.json').read_text())
assert len(set(inputs)) == 60
initial = extra = cases = 0
for d in (40, 50, 60, 70):
    group = inputs[40:] if d == 40 else [gen(d, i) for i in range(20)]
    h = levels(d)
    for i, n in enumerate(group):
        log = []
        assert adaptive(sensor(n), h, log) == n
        initial += h
        extra += len(log)
        choices = [j for j in range(1, h-1) if (2*(n//L**j)) % L]
        j = choices[i % len(choices)]
        r = n//L**j % L
        other = n + ((-r) % L - r)*L**j
        assert other != n and pair(sensor(n), sensor(other), h) > 0
        assert pair(sensor(n), sensor(n), h) == -1
        cases += 1
assert (cases, initial, extra) == (80, 1320, 776)
print('03: 80 exact, 80 mirror pairs separated, 80 equal controls, 776/1320 extra reads')
total = queries = 0
for n in inputs:
    digits = len(str(n))
    for x in points(digits, 'wide'):
        for j in range(0, 3*digits//5, 2):
            d = L**j
            target = tuple((x*x - k*n)//d % B for k in K)
            held = tuple(map(sig, target))
            allowed = {row for row in candidates(x*x, d, held) if tuple(map(sig, row)) == held}
            count, answer = resolve(allowed, lambda i, s, m: target[i]//s % m)
            assert count in (0, 1) and answer == target
            total += 1
            queries += count
assert (total, queries) == (69120, 23)
print('06: 69097 resolved immediately, 23 with one read, 0 mismatches')
