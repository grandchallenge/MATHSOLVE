"""Exact local raw separators and nonadjacent live gate summaries.
Opt-in extension of the protected conditional character solver.
"""
from affine_continuation_sat import basis, reduce_coset, solve_image
from relational_separator_sat import intersection
from hybrid_quadratic_sat import affine, product
from conditional_layer_sat import indices, dot, prepare, Unsupported


def discover(c, cap=12, stages=None):
    """Depth layers (default) or supplied legal antichain stages.
    Exact two-sided raw intersections and future gate projections.
    The output is a final one-bit linear response, including zero-gate cases.
    """
    n, t = c.n, len(c.gates)
    low = (1 << n) - 1
    raw = lambda a: (a >> 1) & low
    gate = lambda a: a >> (n + 1)
    depth, layers = [], []
    for j, (a, b) in enumerate(c.gates):
        if not (0 <= a < 1 << (n+1+j) and 0 <= b < 1 << (n+1+j)):
            raise ValueError("nontriangular gate")
        d = 1 + max((depth[k] for k in indices(gate(a|b))), default=-1)
        depth.append(d)
        if d == len(layers):
            layers.append([])
        layers[d].append(j)
    if not 0 <= c.out < 1 << (n+1+t):
        raise ValueError("invalid output")
    if stages is not None:
        layers = [list(G) for G in stages]
        if any(not G for G in layers) or sorted(j for G in layers for j in G) != list(range(t)):
            raise ValueError("schedule must partition gates into nonempty stages")
        done = 0
        for G in layers:
            if any(gate(a | b) & ~done for j in G for a,b in [c.gates[j]]):
                raise ValueError("schedule must respect all gate dependencies")
            done |= sum(1<<j for j in G)
    layers.append([])
    rows = [[a for j in G for a in c.gates[j]] for G in layers[:-1]] + [[c.out]]
    P = [basis(raw(a) for a in R) for R in rows]
    suffix = [()] * (len(P)+1)
    for i in reversed(range(len(P))):
        suffix[i] = basis(P[i]+suffix[i+1])
    # At cut i, B is the shared raw functional, U the live gate summary.
    B, U, pref, seen = (), (), (), 0
    K, regions, widths = [], [], [(0,0)]
    for i, G in enumerate(layers):
        final = i == len(layers)-1
        V = list(B)
        E = basis(V)
        H = []
        for v in P[i]:
            if reduce_coset(v,E):
                V.append(v); H.append(v); E = basis(V)
        # Newly selected raw forms are independent of ALL earlier raw forms.
        pref2 = basis(pref+P[i])
        assert len(pref2)-len(pref) == len(H)
        K.extend(H)
        old_b, m = len(B), len(H)
        k = old_b + len(U)
        B2 = intersection(pref2,suffix[i+1])
        seen2 = seen | sum(1<<j for j in G)
        U2 = basis(gate(a)&seen2 for R in rows[i+1:] for a in R)
        if max(k,len(B2)+len(U2),int(final)) > cap:
            raise Unsupported("local live interface cap")
        def raw_poly(v, const=0):
            z = solve_image(V,v)
            # private H first, previous raw boundary then previous gate summary.
            w = (z >> old_b) | ((z & ((1<<old_b)-1)) << m)
            return affine((w<<1)|const)
        def past_poly(v):
            return affine(solve_image(U,v) << (m+old_b+1))
        def operand(a):
            return raw_poly(raw(a),a&1)^past_poly(gate(a))
        polys = {j:product(operand(c.gates[j][0]),operand(c.gates[j][1]))
                 for j in G}
        Q = [raw_poly(v) for v in B2]
        for u in U2:
            p = past_poly(u&seen)
            for j in indices(u&~seen):
                p ^= polys[j]
            Q.append(p)
        if final:
            assert not B2 and not U2
            Q = [operand(c.out)]
        regions.append((m,k,tuple(Q),tuple(H)))
        widths.append((len(B2),len(U2)) if not final else (0,1))
        B,U,pref,seen = B2,U2,pref2,seen2
    assert len(basis(K)) == len(K) == len(pref)
    return tuple(K),regions,n-len(K),widths


def solve_local(c,cap=12,stages=None):
    K,regions,unused,widths = discover(c,cap,stages)
    stats = dict(characters=0,response_rows=0,witness_characters=0,
                 witness_rows=0,transitions=0,regions=len(regions),
                 raw_width=max(b for b,g in widths),
                 gate_width=max(g for b,g in widths),
                 width=max(b+g for b,g in widths),
                 join_width=max(sum(widths[i])+sum(widths[i+1])
                                for i in range(len(regions))),
                 acquired_rank=len(K),unused=unused)
    d, parents = [1], []
    for R in regions:
        f = prepare(R,stats)
        e,p = [0]*(1<<len(R[2])),[-1]*(1<<len(R[2]))
        for y,mass in enumerate(d):
            if not mass:
                continue
            W=f(y);stats["transitions"]+=len(W)
            for z,w in enumerate(W):
                if w:
                    e[z]+=mass*w;p[z]=y
        d=e;parents.append(p)
    assert len(d)==2 and sum(d)==1<<len(K)
    if not d[1]:
        return 0,None,stats
    trace=[1]
    for p in reversed(parents):
        z=p[trace[-1]]
        assert z>=0
        trace.append(z)
    trace.reverse()
    values,pos=0,0
    for i,R in enumerate(regions):
        m,k,Q,_=R
        y,z=trace[i],trace[i+1]
        v=0
        for j in range(m):
            free=[1<<a for a in range(j+1,m)]
            if not prepare(R,stats,free,v,True)(y)[z]:
                v|=1<<j
        assert sum(dot(P,v|(y<<m))<<j for j,P in enumerate(Q))==z
        values|=v<<pos;pos+=m
    cols=tuple(sum(((v>>i)&1)<<j for j,v in enumerate(K)) for i in range(c.n))
    x=solve_image(cols,values)
    assert c.evaluate(x)==1
    return d[1]<<unused,x,stats
