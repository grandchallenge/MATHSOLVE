"""Exact SAT contraction with jointly eliminated quadratic gate regions."""
from affine_continuation_sat import basis, solve_image
from relational_separator_sat import (
    coordinates, factors, greedy_tree, intersection, leaf_ok, restrict, tree_leaves,
)
from quadratic_boundary import add, evaluate, histogram, product, witness, ZERO


def discover(c):
    """Group raw-affine gates by overlap of operand subspaces.
    All remaining gates and the output are singleton factors.
    Pairwise overlap is a heuristic, not a complete separator finder.
    """
    t = len(c.gates)
    eligible = [i for i, (a, b) in enumerate(c.gates)
                if (a | b) >> (c.n + 1) == 0]
    spans = {i: basis(v >> 1 for v in c.gates[i]) for i in eligible}
    parent = {i: i for i in eligible}

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for pos, i in enumerate(eligible):
        for j in eligible[:pos]:
            if intersection(spans[i], spans[j]):
                parent[root(i)] = root(j)
    groups = {}
    for i in eligible:
        groups.setdefault(root(i), []).append(i)
    return sorted([tuple(g) for g in groups.values()] +
                  [(i,) for i in range(t + 1) if i not in parent])


def region(c, ids, boundary):
    """U+G is a direct sum; output bits are functions of U.
    Boundary forms become quadratics on assignments to a basis of U.
    """
    U = basis(a >> 1 for i in ids for a in c.gates[i])
    G = tuple(1 << (c.n + i) for i in ids)
    mask = sum(G)
    if any(v & mask for v in U):
        raise ValueError("region has internal gate dependence")
    n = len(U)
    Q = tuple(product(solve_image(U, a >> 1), a & 1,
                      solve_image(U, b >> 1), b & 1)
              for i in ids for a, b in (c.gates[i],))
    polys = []
    for v in boundary:
        m = solve_image(U + G, v)
        p = (0, m & ((1 << n) - 1), frozenset())
        for i, q in enumerate(Q):
            if (m >> (n + i)) & 1:
                p = add(p, q)
        polys.append(p)
    return U, G, Q, tuple(polys)


def columns(rows, n):
    return tuple(sum(((r >> i) & 1) << j for j, r in enumerate(rows))
                 for i in range(n))


def solve(c, groups=None, tree=None, cap=None):
    """Return count, witness, stats, regions, tree.
    Count first; reconstruct one selected branch per node after contraction.
    """
    F = factors(c)
    m = len(F)
    groups = discover(c) if groups is None else [tuple(g) for g in groups]
    if any(not g for g in groups) or sorted(i for g in groups for i in g) != list(range(m)):
        raise ValueError("invalid factor partition")
    if any(m - 1 in g and len(g) > 1 for g in groups):
        raise ValueError("output must be a singleton")
    spans = [basis(v for i in g for v in F[i][0]) for g in groups]
    if tree is None:
        tree, rankwork = greedy_tree([(v, (), 0) for v in spans])
    else:
        rankwork = 0
    if sorted(tree_leaves(tree)) != list(range(len(groups))):
        raise ValueError("invalid region tree")
    stats = dict(width=0, join_width=0, regions=len(groups), rankwork=rankwork,
                 gauss_calls=0, witness_gauss_calls=0, transitions=0)

    def go(T, ids):
        V = basis(v for i in ids for v in spans[i])
        B = intersection(V, basis(v for i, s in enumerate(spans) if i not in ids for v in s))
        b = len(B)
        stats["width"] = max(stats["width"], b)
        if cap is not None and b > cap:
            raise OverflowError("boundary cap")
        if isinstance(T, int):
            g = groups[T]
            if g == (m - 1,):
                h = [0] * (1 << b)
                choices = [None] * len(h)
                fc, bc = coordinates(V, F[-1][0]), coordinates(V, B)
                for z in range(1 << len(V)):
                    if leaf_ok(F[-1], restrict(z, fc)):
                        k = restrict(z, bc)
                        h[k] += 1
                        choices[k] = z
                return (V, B, h, choices, None)
            U, G, Q, polys = region(c, g, B)
            stats["gauss_calls"] += 1 << b
            h = histogram(polys, (1 << len(U)) - 1)
            return (V, B, h, None, (U, G, Q, polys))
        L, R = T
        li = set(tree_leaves(L))
        l = go(L, li)
        r = go(R, ids - li)
        S = basis(l[1] + r[1])
        stats["join_width"] = max(stats["join_width"], len(S))
        if cap is not None and len(S) > 2 * cap:
            raise OverflowError("join cap")
        lc, rc, bc = coordinates(S, l[1]), coordinates(S, r[1]), coordinates(S, B)
        h = [0] * (1 << b)
        choices = [None] * len(h)
        for z in range(1 << len(S)):
            stats["transitions"] += 1
            i, j = restrict(z, lc), restrict(z, rc)
            if l[2][i] and r[2][j]:
                k = restrict(z, bc)
                h[k] += l[2][i] * r[2][j]
                if choices[k] is None:
                    choices[k] = (i, j)
        return (V, B, h, choices, (l, r))

    def recover(T, node, key):
        V, B, h, choices, child = node
        assert h[key]
        if isinstance(T, int):
            if child is None:
                return choices[key]
            U, G, Q, polys = child
            stats["witness_gauss_calls"] += len(U) * (1 << len(B))
            x = witness(polys, (1 << len(U)) - 1, key)
            y = x | (sum(evaluate(q, x) << i for i, q in enumerate(Q)) << len(U))
            return restrict(y, coordinates(U + G, V))
        l, r = child
        i, j = choices[key]
        a, b = recover(T[0], l, i), recover(T[1], r, j)
        return solve_image(columns(coordinates(V, l[0] + r[0]), len(V)),
                           a | (b << len(l[0])))

    root = go(tree, set(range(len(groups))))
    V, B, h = root[:3]
    assert not B
    if not h[0]:
        return 0, None, stats, groups, tree
    z = recover(tree, root, 0)
    D = c.n + len(c.gates)
    raw = solve_image(columns(V, D), z) & ((1 << c.n) - 1)
    assert c.evaluate(raw) == 1
    return h[0] << (D - len(V)), raw, stats, groups, tree
