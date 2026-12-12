"""Five-axis phase observations, adjacent digits and four-multiplier consistency."""
from math import gcd
L = 2310
M = (2, 3, 5, 7, 11)
p = 2311
assert all((p % d for d in range(2, 49)))
assert pow(3, L, p) == 1 and all((pow(3, L // q, p) != 1 for q in M))
assert gcd(2927, L) == 1 and sum((L // q for q in M)) == 2927

def chord(n, t):
    return sum((pow(3, n * t * (L // q) % L, p) for q in M)) % p

def C(n):
    return tuple((chord(n, t) for t in (1, 13, 17)))

def A(n):
    return tuple((x * y % p for x, y in zip(C(n), C(-n))))
import hashlib
from collections import defaultdict, Counter
from itertools import product
table = defaultdict(list)
for i in range(L):
    table[A(i)].append(i)
assert all((set(table[A(i)]) == {i, -i % L} for i in range(L)))

def levels(d):
    h = 1
    while L ** h < 10 ** d:
        h += 1
    return h

def gen(d, i):
    return 10 ** (d - 1) + int.from_bytes(hashlib.sha512(f'AA3/{d}/{i}'.encode()).digest(), 'big') % (9 * 10 ** (d - 1))

def sensor(n):

    def read(d, m):
        q = n // d
        if m == -1:
            return A(q + 1)
        return A(q) if m == 0 else q % m
    return read

def screen(read, h):
    return [table[read(L ** j, 0)] for j in range(h)]

def choose(S):
    options = []
    for j, a in enumerate(S):
        if len(a) == 1:
            continue
        for m in M:
            if len({x % m for x in a}) == 2:
                options.append((-1, m, j, 1))
            if j + 1 < len(S) and len(S[j + 1]) == 2:
                vals = {(x // m + L // m * y) % m for x, y in product(a, S[j + 1])}
                if len(vals) == 4:
                    options.append((-2, m, j, m))
    return min(options)

def update(S, op, read):
    neg, m, j, s = op
    v = read(L ** j * s, m)
    if s == 1:
        S[j] = [x for x in S[j] if x % m == v]
    else:
        (x, y), = [(x, y) for x, y in product(S[j], S[j + 1]) if (x // m + L // m * y) % m == v]
        S[j] = [x]
        S[j + 1] = [y]
    assert len(S[j]) == 1
    return v

def adaptive(read, h, log=None):
    S = screen(read, h)
    while any((len(a) > 1 for a in S)):
        op = choose(S)
        v = update(S, op, read)
        if log is not None:
            log.append((op, v))
    return sum((a[0] * L ** j for j, a in enumerate(S)))

def pair(f, g, h):
    S = screen(f, h)
    if S != screen(g, h):
        return 0
    for i in range(1, h + 1):
        if all((len(a) == 1 for a in S)):
            break
        op = choose(S)
        _, m, j, s = op
        if update(S, op, f) != g(L ** j * s, m):
            return i
    return -1
K = (1, 2, 3, 5)
B = L * L
S = 128
H = [min(i, L - i) for i in range(L)]
assert len(set(map(C, range(L)))) == L and len(set(map(A, range(L)))) == 1156
assert all((A(i) == A(H[i]) for i in range(L)))
opts = [tuple(sorted({i, -i % L})) for i in range(L)]

def strings(a, b):
    return next((m for m in M if len({(x + L * y) // m % m for x in a for y in b}) == 4), 0)

def sig(u):
    return (H[u % L], H[u // L])

def candidates(sq, d, h):
    cuts = {0}
    for k in K[1:]:
        t = (k - 1) * sq
        for i in range(k):
            r = (t % d + i * d + k - 1) // k
            if r < d:
                cuts.add(r)
    rows = set()
    for a, b in product(opts[h[0][0]], opts[h[0][1]]):
        u = a + L * b
        for r in cuts:
            row = tuple(((k * u + (k * r - (k - 1) * sq) // d) % B for k in K))
            rows.add(row)
    return rows

def resolve(rows, read):
    if len(rows) == 1:
        return (0, next(iter(rows)))
    for m in M:
        for i in range(len(next(iter(rows)))):
            for s in (1, m, L):
                lut = {v[i] // s % m: v for v in rows}
                if len(lut) == len(rows):
                    return (1, lut[read(i, s, m)])
    return (2, None)

def points(D, mode):
    if mode == 'local':
        return list(range(S))
    return [int.from_bytes(hashlib.sha512(f'aa6:{i}'.encode()).digest(), 'big') % 10 ** D for i in range(S)]
