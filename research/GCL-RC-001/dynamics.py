"""WP04: exact counts, independent edge enumeration and ungated passage times."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import factorial, comb, prod
import numpy as np


def parts(n, least=3):
    if n == 0:
        yield ()
    for k in range(least,n+1):
        for tail in parts(n-k,k):
            yield (k,)+tail


def multiplicity(p):
    return factorial(sum(p))//prod((2*k)**a*factorial(a) for k,a in Counter(p).items())


def counts(p):
    # Denominator n(n-1): two alternatives for each unordered edge pair.
    n = sum(p)
    c = Counter()
    for i,k in enumerate(p):
        rest = list(p)
        rest.pop(i)
        for a in range(3,k//2+1):
            c[tuple(sorted(rest+[a,k-a]))] += k if 2*a != k else k//2
        for j in range(i+1,len(p)):
            b = p[j]
            leftover = rest.copy()
            leftover.pop(j-1)
            c[tuple(sorted(leftover+[b+k]))] += 2*k*b
    c[p] = n*(n-1)-sum(c.values())
    assert c[p] >= 0
    return c


def enumerate_pairs(p):
    edges = set()
    n = 0
    for k in p:
        edges.update(tuple(sorted((n+i,n+(i+1)%k))) for i in range(k))
        n += k
    c = Counter()
    for e,f in combinations(sorted(edges),2):
        a,b = e
        for u,v in (f,f[::-1]):
            new = {tuple(sorted((a,u))),tuple(sorted((b,v)))}
            if len(set(e+f))<4 or new & edges:
                c[p] += 1
                continue
            adj = [set() for _ in range(n)]
            for x,y in (edges-{e,f})|new:
                adj[x].add(y)
                adj[y].add(x)
            left = set(range(n))
            sizes = []
            while left:
                start = len(left)
                todo = [left.pop()]
                while todo:
                    fresh = adj[todo.pop()] & left
                    left -= fresh
                    todo.extend(fresh)
                sizes.append(start-len(left))
            c[tuple(sorted(sizes))] += 1
    return c


def run(n):
    P = list(parts(n))
    assert P[-1] == (n,)
    ix = {p:i for i,p in enumerate(P)}
    W = [multiplicity(p) for p in P]
    prob = F(W[-1],sum(W))
    rates = np.zeros((len(P),len(P)))
    rows = [counts(p) for p in P]
    for i,p in enumerate(P):
        if n<=15:
            assert rows[i] == enumerate_pairs(p)
        for q,c in rows[i].items():
            j = ix[q]
            assert W[i]*c == W[j]*rows[j][p]
            if i!=j:
                rates[i,j] = c/(n-1)
        rates[i,i] = -rates[i].sum()
    hold = F(2*(n-1),n*(n-5))
    assert (n*(n-1)-rows[-1][(n,)])*hold == n-1
    A = -rates[:-1,:-1]
    h = np.linalg.solve(A,np.ones(len(P)-1))
    assert np.max(abs(A@h-1)) < 1e-9
    away = hold*(1/prob-1)
    assert abs((rates[-1,:-1]@h)*float(hold)-float(away)) < 1e-9
    # Passage from a fresh uniform four-set. Return before refresh counts.
    a = 1/(n-1)
    C = comb(n,4)
    R = rates[:-1,:-1].copy()
    np.fill_diagonal(R,0)
    R /= C*(1+3*a)
    kill = rates[:-1,-1]/(C*(1+2*a))
    np.fill_diagonal(R,-R.sum(axis=1)-kill)
    g = np.linalg.solve(-R,1-kill)
    assert np.max(abs(-R@g-(1-kill))) < 1e-8
    assert np.all(g>0)
    if n==6:
        # Independent active/inactive CTMC on two triangles: 9 of 15 marks work.
        u = np.linalg.solve([[.4+.4,-.4],[-.6,.6]],[1.,1.])
        assert np.isclose(g[0], .6*u[0]+.4*u[1])
    if n%3==0:
        print(n,len(P),*(f'{float(x):.7g}' for x in
              (prob,hold,h[0],away,hold*comb(n,4),away*comb(n,4),g[0])))


    return g[0]

print('n partitions P_connected hold from_triangles excursion four_hold four_excursion four_from_triangles')
for n in range(6,31):
    run(n)
# Count all valid connected-state split events, conditioning on the four marks.
for n in range(6,17):
    sites = range(n)
    total = 0
    for marks in combinations(sites,4):
        active = [i for i in marks if (i+1)%n in marks]
        total += sum(3<=j-i<=n-3 for i,j in combinations(active,2))
    assert total == n*(n-5)//2

# Each pair of disjoint marked edges capable of a split or merger is unique
# on its marked four-set. Verify this and the full triangle of reconnections.
def check_gate(p):
    edges = set()
    n = 0
    for k in p:
        edges.update(tuple(sorted((n+i,n+(i+1)%k))) for i in range(k))
        n += k
    by_set = Counter()
    for e,f in combinations(edges,2):
        mark = frozenset(e+f)
        if len(mark)<4:
            continue
        # Removing these edges leaves no internal edge on the marks
        # exactly when paths can be closed into two simple cycles.
        if any(set(g)<=mark for g in edges-{e,f}):
            continue
        by_set[mark] += 1
    assert all(x==1 for x in by_set.values())
    merges = sum(a*b for a,b in combinations(p,2))
    splits = sum(k*(k-5)//2 for k in p if k>=6)
    assert len(by_set) == merges+splits


for n in range(6,15):
    for p in parts(n):
        check_gate(p)

print('PASS')
