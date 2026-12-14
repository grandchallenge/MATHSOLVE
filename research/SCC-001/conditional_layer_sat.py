"""Exact adjacent-layer conditional quadratic response, for SCC-001.

Uses actual chronological AND/XOR masks. Unsupported layouts raise
Unsupported; no false UNSAT, no independent certification or general SAT claim.
"""
from affine_continuation_sat import basis, reduce_coset, solve_image
from relational_separator_sat import intersection, parity
from hybrid_quadratic_sat import affine, product, inverse


class Unsupported(ValueError):
    pass


def indices(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def dot(P, x):
    return sum((x & a) == a for a in P) & 1


def discover(c, cap=10):
    n = c.n
    low = (1 << n) - 1
    raw = lambda a: (a >> 1) & low
    gate = lambda a: a >> (n + 1)
    depth, layers = [], []
    for j, (a, b) in enumerate(c.gates):
        ds = list(indices(gate(a | b)))
        if any(k >= j for k in ds):
            raise Unsupported("nontriangular gate")
        d = 1 + max((depth[k] for k in ds), default=-1)
        if any(depth[k] != d - 1 for k in ds):
            raise Unsupported("nonadjacent dependency")
        depth.append(d)
        if d == len(layers):
            layers.append([])
        layers[d].append(j)
    if not layers or any(k >= len(depth) or depth[k] != len(layers)-1
                         for k in indices(gate(c.out))):
        raise Unsupported("output outside final layer")
    P = [basis(raw(a) for j in G for a in c.gates[j]) for G in layers]
    # Every direction shared with another region or the output is retained.
    L = basis([raw(c.out)] + [v for i, p in enumerate(P)
              for v in intersection(p, basis([raw(c.out)] +
                  [u for j, q in enumerate(P) if j != i for u in q]))])
    U = [basis(gate(a) for a in ([c.out] if i+1 == len(layers) else
          [a for j in layers[i+1] for a in c.gates[j]]))
         for i in range(len(layers))]
    if len(L) > cap or any(len(u) > cap for u in U):
        raise Unsupported("interface cap")
    K = list(L)
    regions = []
    for i, G in enumerate(layers):
        V = list(L)
        E = basis(V)
        private = []
        for p in P[i]:
            if reduce_coset(p, E):
                V.append(p)
                private.append(p)
                E = basis(V)
        K.extend(private)
        m, b = len(private), len(L)
        prev = U[i-1] if i else ()
        def operand(a):
            z = solve_image(V, raw(a))
            # Private variables first; then the global shared input
            # interface, then the immediately preceding gate summaries.
            v = (z >> b) | ((z & ((1 << b)-1)) << m)
            v |= solve_image(prev, gate(a)) << (m+b)
            return affine((v << 1) | (a & 1))
        polys = {j: product(operand(c.gates[j][0]),
                            operand(c.gates[j][1])) for j in G}
        Q = []
        for u in U[i]:
            p = set()
            for j in indices(u):
                p ^= polys[j]
            Q.append(p)
        regions.append((m, b+len(prev), tuple(Q), tuple(private)))
    rank = len(basis(K))
    full = len(basis([raw(c.out)] + [v for p in P for v in p]))
    if rank != len(K) or rank != full or rank > n:
        raise AssertionError("private quotient independence")
    return (L, tuple(K), regions, n-rank, solve_image(L,raw(c.out)),
            solve_image(U[-1],gate(c.out)), c.out & 1)


def character(P, n, b, free, shift):
    """Compile a character as affine support, quadratic sign, fixed magnitude."""
    polar = [0] * n
    for a in P:
        if a.bit_count() == 2 and a < (1 << n):
            i, j = tuple(indices(a))
            polar[i] ^= 1 << j
            polar[j] ^= 1 << i
    def B(u,v):
        return sum(parity(polar[i] & v) for i in indices(u)) & 1
    rem, pairs = list(free), []
    while rem:
        ij = next(((i,j) for i in range(len(rem))
                   for j in range(i+1,len(rem)) if B(rem[i],rem[j])), None)
        if ij is None:
            break
        i,j = ij
        u,v = rem[i], rem[j]
        pairs.append((u,v))
        rem = [w ^ (u if B(w,v) else 0) ^ (v if B(w,u) else 0)
               for k,w in enumerate(rem) if k not in ij]
    def A(v):
        a = dot(P,shift^v) ^ dot(P,shift)
        m = sum((dot(P,shift^v^(1<<(n+j))) ^
                 dot(P,shift^(1<<(n+j))) ^ a) << j for j in range(b))
        return a,m
    pp = [(A(u),A(v)) for u,v in pairs]
    rr = [A(w) for w in rem]
    amp = 1 << (len(free)-len(pairs))
    val = lambda f,y: f[0] ^ parity(f[1]&y)
    def evaluate(y):
        if any(val(w,y) for w in rr):
            return 0
        s = dot(P,shift | (y << n))
        for u,v in pp:
            s ^= val(u,y) & val(v,y)
        return -amp if s else amp
    return evaluate


def prepare(R, stats, free=None, shift=0, witness=False):
    n,b,Q,_ = R
    free = [1<<i for i in range(n)] if free is None else free
    fs = []
    for lam in range(1<<len(Q)):
        P = set()
        for j in indices(lam):
            P ^= Q[j]
        fs.append(character(P,n,b,free,shift))
    stats["witness_characters" if witness else "characters"] += len(fs)
    def response(y):
        stats["witness_rows" if witness else "response_rows"] += 1
        W = inverse([f(y) for f in fs])
        assert sum(W) == 1<<len(free)
        return W
    return response


def solve_conditional(c, cap=10):
    L,K,regions,unused,oraw,ogate,oc = discover(c,cap)
    b = len(L)
    stats = dict(characters=0,response_rows=0,witness_characters=0,
                 witness_rows=0,transitions=0,shared=b,regions=len(regions),
                 private_rank=sum(R[0] for R in regions),
                 interfaces=[len(R[2]) for R in regions],unused=unused)
    F = [prepare(R,stats) for R in regions]
    count, chosen = 0,None
    for s in range(1<<b):
        d, parents = [1],[]
        for R,f in zip(regions,F):
            e,p = [0]*(1<<len(R[2])),[-1]*(1<<len(R[2]))
            for y,mass in enumerate(d):
                if not mass:
                    continue
                W = f(s | (y<<b))
                stats["transitions"] += len(W)
                for z,w in enumerate(W):
                    if w:
                        e[z] += mass*w
                        p[z] = y
            d = e
            parents.append(p)
        for z,mass in enumerate(d):
            if oc ^ parity(oraw&s) ^ parity(ogate&z):
                count += mass << unused
                if mass and chosen is None:
                    chosen = s,z,parents
    if chosen is None:
        assert count == 0
        return 0,None,stats
    s,z,parents = chosen
    trace = [z]
    for p in reversed(parents):
        z = p[z]
        assert z >= 0
        trace.append(z)
    trace.reverse()
    values,pos = s,b
    for i,R in enumerate(regions):
        n = R[0]
        y,z = s | (trace[i]<<b),trace[i+1]
        v = 0
        for j in range(n):
            free = [1<<k for k in range(j+1,n)]
            if not prepare(R,stats,free,v,True)(y)[z]:
                v |= 1<<j
        assert sum(dot(P,v | (y<<n))<<j for j,P in enumerate(R[2])) == z
        values |= v << pos
        pos += n
    cols = tuple(sum(((v>>i)&1)<<j for j,v in enumerate(K)) for i in range(c.n))
    x = solve_image(cols,values)
    assert c.evaluate(x) == 1
    return count,x,stats


def solve_auto(c, cap=10, response_cap=12, separator_cap=12):
    """Fail-closed dispatch; unsupported structures use the protected baseline."""
    try:
        count,x,stats = solve_conditional(c,cap)
        return count,x,dict(stats,route="conditional")
    except Unsupported as e:
        from hybrid_quadratic_sat import solve_hybrid
        count,x,stats = solve_hybrid(c,response_cap,separator_cap)
        return count,x,dict(stats,route="hybrid",reason=str(e))
