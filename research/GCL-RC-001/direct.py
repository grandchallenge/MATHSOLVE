"""Marked-cycle gate check on specific marked vertices via horizontal edge re-pairing."""
from itertools import combinations
from functools import cache
from collections import deque
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


def check(n):
    def edge(i,j):
        return tuple(sorted((i,j)))
    start = frozenset(edge(b+i,b+(i+1)%3) for b in range(0,n,3) for i in range(3))
    marks = list(combinations(range(n),4))
    @cache
    def sizes(g):
        left = set(range(n))
        result = []
        while left:
            old = len(left)
            stack = [left.pop()]
            while stack:
                v = stack.pop()
                for a,b in g:
                    if v==a or v==b:
                        u = a+b-v
                        if u in left:
                            left.remove(u)
                            stack.append(u)
            result.append(old-len(left))
        return tuple(sorted(result))
    def key(g,M):
        # For fixed marks, collapse by multiset of vertex strings around rings.
        adj = [set() for _ in range(n)]
        for a,b in g:
            adj[a].add(b)
            adj[b].add(a)
        left = set(range(n))
        words = []
        while left:
            v = min(left)
            s = ''
            while v in left:
                left.remove(v)
                s += str(int(v in M))
                v = next(iter(adj[v]&left),v)
            words.append(min(w[i:]+w[:i] for w in (s,s[::-1]) for i in range(len(s))))
        return tuple(sorted(words))
    startkey = ('fresh',sizes(start))
    ids = {startkey:0}
    todo = deque([(start,None)])
    A, rhs = [], []
    while todo:
        g,M = todo.popleft()
        i = len(rhs)
        def add(x,y,w):
            if len(sizes(x))==1:
                return
            jkey = ('fresh',sizes(x)) if y is None else key(x,y)
            if jkey not in ids:
                ids[jkey] = len(ids)
                todo.append((x,y))
            A.append((i,ids[jkey],-w))
        if M is None:
            rhs.append(0.)
            A.append((i,i,1.))
            for m in marks:
                add(g,m,1/len(marks))
        else:
            rhs.append(1.)
            add(g,None,1.)
            diag = 1.
            for e,f in combinations(g,2):
                if set(e+f)!=set(M):
                    continue
                for u,v in (f,f[::-1]):
                    new = {edge(e[0],u),edge(e[1],v)}
                    if new & g:
                        continue
                    diag += 1/(n-1)
                    add((g-{e,f})|new,M,1/(n-1))
            A.append((i,i,diag))
    row,col,val = zip(*A)
    sol = spsolve(coo_matrix((val,(row,col))).tocsr(),rhs)
    print(n,len(ids),sol[0])
    assert np.isclose(sol[0], dynamics.run(n), rtol=1e-10, atol=1e-10)


import dynamics
for n in (6,9,12,15):
    check(n)
