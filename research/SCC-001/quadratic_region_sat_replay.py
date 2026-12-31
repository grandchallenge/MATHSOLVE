"""Finite independent checks and a scalable semantic-region benchmark."""
import json
import random
from affine_continuation_sat import Circuit, basis
from relational_separator_sat import contract, balanced, factors, greedy_tree
from quadratic_boundary import add, evaluate, gauss_sum, histogram, product, witness, ZERO
from quadratic_region_sat import solve

def tests():
    rng = random.Random(4316)
    witness_checks = 0
    for n in range(7):
        for _ in range(40):
            p = [product(rng.randrange(1 << n), rng.randrange(2),
                         rng.randrange(1 << n), rng.randrange(2)) for _ in range(4)]
            q = ZERO
            for a in p:
                q = add(q, a)
            assert gauss_sum(q, (1 << n) - 1) == sum((-1)**evaluate(q, x) for x in range(1 << n))
            h = histogram(p, (1 << n) - 1)
            ref = [0] * 16
            for x in range(1 << n):
                ref[sum(evaluate(a, x) << j for j, a in enumerate(p))] += 1
            assert h == ref
            for k, m in enumerate(h):
                if m:
                    w = witness(p, (1 << n) - 1, k)
                    assert sum(evaluate(a, w) << j for j, a in enumerate(p)) == k
                    witness_checks += 1
    for n in range(7):
        for _ in range(40):
            c = Circuit(n)
            for j in range(rng.randrange(9)):
                lim = 1 << (1 + n + j if rng.randrange(2) else 1 + n)
                c.AND(rng.randrange(lim), rng.randrange(lim))
            c.out = rng.randrange(1 << (1 + n + len(c.gates)))
            ct, w, *_ = solve(c)
            ref = sum(c.evaluate(x) for x in range(1 << n))
            old = contract(c, balanced(list(range(len(c.gates) + 1))))
            assert ct == ref == old[0] and (w is None) == (ct == 0)
            if w is not None:
                assert c.evaluate(w)
    c = Circuit(2)
    g = c.AND(2, 4)
    c.out = c.AND(g, 2)
    for groups in [[(0,1),(2,)], [(0,),(0,),(2,)]]:
        try:
            solve(c, groups=groups)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid region accepted")
    print(json.dumps(dict(quadratic_fixtures=280, positive_boundary_witnesses=witness_checks,
                          whole_circuit_fixtures=280, prior_contraction_comparisons=280,
                          invalid_partition_rejections=2)))

def grid(side, blocks, dense, mixed=False):
    h = side * side
    n = h * blocks
    edges = [(i*side+j,i*side+j+1) for i in range(side) for j in range(side-1)]
    edges += [(i*side+j,(i+1)*side+j) for i in range(side-1) for j in range(side)]
    # Independent exact signed-sum count for bipartite grid:
    # sum over one color is zero unless all its linear coefficients vanish.
    left = [i for i in range(h) if (i//side+i%side)%2==0]
    right = set(range(h)) - set(left)
    cols = [sum(1<<u for u in right if (v,u) in edges or (u,v) in edges) for v in left]
    r = len(basis(cols))
    single = ((1<<h) - (1<<(h-r)))//2
    f = [1<<(i+1) for i in range(n)]
    if dense:
        rng = random.Random(20261214+n)
        for _ in range(12*n):
            a,b = rng.sample(range(n),2)
            f[a] ^= f[b]
    c = Circuit(n)
    outputs = []
    for k in range(blocks):
        s = 0
        for a,b in edges:
            s ^= c.AND(f[h*k+a],f[h*k+b])
        outputs.append(s)
    # Nonlinear outer tree. Independent block distribution gives product.
    masses = [(1<<h, single)] * blocks
    level = 0
    while len(outputs)>1:
        nxt, nm = [], []
        for i in range(0,len(outputs),2):
            if i+1==len(outputs):
                nxt.append(outputs[i]); nm.append(masses[i]); continue
            a,b = outputs[i:i+2]
            na,ca = masses[i]; nb,cb = masses[i+1]
            g = c.AND(a,b)
            if mixed and level%2==0:
                nxt.append(a^b^g)  # OR
                nm.append((na*nb, ca*nb+na*cb-ca*cb))
            else:
                nxt.append(g); nm.append((na*nb,ca*cb))
        outputs,masses = nxt,nm
        level += 1
    c.out = outputs[0]
    expected = masses[0][1]
    ct,w,st,groups,_ = solve(c)
    assert ct == expected and c.evaluate(w)
    assert sorted(len(g) for g in groups if len(g)>1)==[len(edges)]*blocks
    if n<=18:
        assert ct == sum(c.evaluate(x) for x in range(1<<n))
    old = None
    if n<=64:
        T,_=greedy_tree(factors(c))
        a,_,old=contract(c,T,cap=16)
        assert a==ct
    print(json.dumps(dict(side=side,blocks=blocks,inputs=n,gates=len(c.gates),dense=dense,mixed=mixed,
                          expected_count=str(expected),hybrid=st,original=old)))

if __name__=="__main__":
    tests()
    for side,blocks in [(2,2),(3,2),(4,4),(6,4),(8,4)]:
        grid(side,blocks,True)
    grid(3,2,True,True)
    grid(6,4,True,True)
    grid(8,4,True,True)
    print("PASS exact semantic-region replay")
