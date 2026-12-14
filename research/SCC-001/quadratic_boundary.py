"""Exact joint quadratic response counts, with a single witness descent.

Polynomials are (constant, linear bitmask, unordered quadratic pairs).
Coordinates are F2 bits; Boolean reduction x*x=x is used throughout.
"""
from relational_separator_sat import parity

ZERO = (0, 0, frozenset())


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def add(a, b):
    return a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2]


def product(a, ac, b, bc):
    """Multiply two affine forms in Boolean ANF."""
    pairs = set()
    for i in bits(a):
        for j in bits(b):
            if i != j:
                p = (min(i, j), max(i, j))
                pairs.symmetric_difference_update((p,))
    return ac & bc, (a & b) ^ (a if bc else 0) ^ (b if ac else 0), frozenset(pairs)


def fix(q, i, value):
    c, l, pairs = q
    bit = 1 << i
    if value and l & bit:
        c ^= 1
    rest = set()
    for a, b in pairs:
        if i in (a, b):
            if value:
                l ^= 1 << (b if a == i else a)
        else:
            rest.add((a, b))
    return c, l & ~bit, frozenset(rest)


def evaluate(q, x):
    c, l, pairs = q
    return c ^ parity(l & x) ^ (sum(((x >> i) & (x >> j) & 1) for i, j in pairs) & 1)


def gauss_sum(q, active):
    """Sum (-1)^q over all active bits, in polynomial time.
    A pair xy + x*a + y*b + r sums to 2*(-1)^(r+a*b).
    """
    factor = 1
    while q[2]:
        i, j = min(q[2])
        assert active & (1 << i) and active & (1 << j)
        c, l, pairs = q
        a = b = 0
        rest = set()
        for u, v in pairs:
            if (u, v) == (i, j):
                continue
            if i in (u, v):
                a ^= 1 << (v if u == i else u)
            elif j in (u, v):
                b ^= 1 << (v if u == j else u)
            else:
                rest.add((u, v))
        mask = (1 << i) | (1 << j)
        q = add((c, l & ~mask, frozenset(rest)),
                product(a, (l >> i) & 1, b, (l >> j) & 1))
        active &= ~mask
        factor *= 2
    c, l, _ = q
    assert not (l & ~active)
    return 0 if l else (-1 if c else 1) * factor * (1 << active.bit_count())


def spectra(polys, active):
    """All character sums of the joint boundary vector."""
    combinations = [ZERO]
    for q in polys:
        combinations += [add(p, q) for p in combinations]
    return [gauss_sum(q, active) for q in combinations]


def histogram(polys, active):
    """All exact integer counts via one inverse Walsh transform."""
    a = spectra(polys, active)
    stride = 1
    while stride < len(a):
        for i in range(0, len(a), 2 * stride):
            for j in range(i, i + stride):
                x, y = a[j], a[j + stride]
                a[j], a[j + stride] = x + y, x - y
        stride *= 2
    scale = len(a)
    assert all(v >= 0 and v % scale == 0 for v in a)
    counts = [v // scale for v in a]
    assert sum(counts) == 1 << active.bit_count()
    return counts


def witness(polys, active, beta):
    """One witness for a positive requested boundary entry.
    Conditional character sums make greedy bit fixing exact.
    """
    original = tuple(polys)
    x = 0
    for i in bits(active):
        tail = active & ~(1 << i)
        p0 = tuple(fix(q, i, 0) for q in polys)
        a = spectra(p0, tail)
        numerator = sum((-v if parity(k & beta) else v) for k, v in enumerate(a))
        assert numerator >= 0 and numerator % len(a) == 0
        if numerator:
            polys = p0
        else:
            x |= 1 << i
            polys = tuple(fix(q, i, 1) for q in polys)
        active = tail
    if sum(evaluate(q, x) << j for j, q in enumerate(original)) != beta:
        raise ValueError("boundary entry has no witness")
    return x
