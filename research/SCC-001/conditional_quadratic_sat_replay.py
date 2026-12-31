"""Exact comparisons for locally conditioned quadratic banks."""
from random import Random
from affine_continuation_sat import Circuit
from affine_continuation_sat_replay import brute,dense_basis
from hybrid_quadratic_sat import (solve_hybrid,solve_conditional,choose_conditional_bank,build,
                                  walsh,inverse)
from hybrid_quadratic_sat_replay import grid_edges
from relational_separator_sat import restrict,leaf_ok

def fixture(h,k,rng,dense=True):
    n=2+h*k*k;c=Circuit(n)
    X=dense_basis(n,rng) if dense else [1<<(i+1) for i in range(n)]
    state=c.AND(*X[:2]);bank=[]
    for i in range(h):
        Y=X[2+i*k*k:2+(i+1)*k*k]
        P=0
        for u,v in grid_edges(k):
            bank.append(len(c.gates));P^=c.AND(Y[u]^state,Y[v]^state)
        bank.append(len(c.gates));R=c.AND(Y[0]^state,state^1)
        state=c.AND(P^state,R^1)
    c.out=state
    return c,bank

def signed_quadratic(n,edges,lin,const):
    # Independent adjacency-matrix implementation; eliminate pairs.
    rows=[0]*n
    for i,j in edges:rows[i]^=1<<j;rows[j]^=1<<i
    live=(1<<n)-1;scale=1
    while True:
        i=next((i for i in range(n) if live>>i&1 and rows[i]&live),None)
        if i is None:break
        j=((rows[i]&live)&-(rows[i]&live)).bit_length()-1
        live^=(1<<i)|(1<<j);a=rows[i]&live;b=rows[j]&live
        ai=lin>>i&1;bj=lin>>j&1
        const^=ai&bj
        lin^=(a if bj else 0)^(b if ai else 0)^(a&b)
        for u in range(n):
            if live>>u&1:
                rows[u]^=((b if a>>u&1 else 0)^(a if b>>u&1 else 0))&~(1<<u)
        scale*=2
    return 0 if lin&live else (-1 if const else 1)*scale*(1<<live.bit_count())

def local_distribution(k,s):
    # Translate y=x+s. P is the grid parity on y; R=y0*(1+s).
    # Enumerate the two endpoints only and count P by independent elimination.
    n=k*k;W=[0]*4
    for a in (0,1):
        for b in (0,1):
            edges=[];lin=const=0
            for u,v in grid_edges(k):
                if v<2:const^=a&b
                elif u<2:
                    if (a,b)[u]:lin^=1<<(v-2)
                else:edges.append((u-2,v-2))
            signed=signed_quadratic(n-2,edges,lin,const)
            ones=((1<<(n-2))-signed)//2
            r=a&(s^1)
            W[2*r]+= (1<<(n-2))-ones
            W[2*r+1]+=ones
    return W

def reference(h,k):
    W=[local_distribution(k,s) for s in (0,1)]
    D=[3,1]
    for _ in range(h):
        E=[0,0]
        for s in (0,1):
            for z,m in enumerate(W[s]):
                E[((z&1)^s)&((z>>1)^1)]+=D[s]*m
        D=E
    return D[1]

def shared(h,rng,raw_tail=False,expose_y=True):
    # Two upstream bits, shared raw boundary y, and independent private pairs.
    n=5+2*h;c=Circuit(n);X=dense_basis(n,rng)
    y=X[0];u=c.AND(X[1],X[2]);v=c.AND(X[3],X[4]);s=u^v
    bank=[]
    for i in range(h):
        a,b=X[5+2*i:7+2*i]
        bank.extend((len(c.gates),len(c.gates)+1))
        p=c.AND(a^s^y,b^u);r=c.AND(a^v,b^y)
        s=c.AND(s^p,r^(y if raw_tail else 0))
    c.out=s^(y if expose_y else 0)
    return c,bank

def shared_reference(h,raw_tail=False,expose_y=True):
    total=0
    for y in (0,1):
        for u in (0,1):
            for v in (0,1):
                D=[int((u^v)==0),int((u^v)==1)]
                for _ in range(h):
                    E=[0,0]
                    for s in (0,1):
                        for a in (0,1):
                            for b in (0,1):
                                p=(a^s^y)&(b^u);r=(a^v)&(b^y)
                                E[(s^p)&(r^(y if raw_tail else 0))]+=D[s]
                    D=E
                total+=D[1^(y if expose_y else 0)]*(1 if u else 3)*(1 if v else 3)
    return total

def reduced_histogram(c,bank):
    # Compare every reduced coordinate assignment, including impossible
    # summaries and mutually inconsistent retained gate values.
    F,D,L,records,free,_=build(c,bank=bank)
    expected=[0]*(1<<D);bs=set(bank)
    other=[j for j in range(len(c.gates)) if j not in bs]
    for x in range(1<<c.n):
        g=0;state=1|(x<<1)
        for j,(a,b) in enumerate(c.gates):
            bit=((state&a).bit_count()&(state&b).bit_count())&1
            g|=bit<<j;state|=bit<<(c.n+1+j)
        if not (state&c.out).bit_count()&1:continue
        v=restrict(x,L)|sum(((g>>j)&1)<<(len(L)+i) for i,j in enumerate(other))
        for G,V,d,U,P,start,forms,C in records:
            v|=restrict(g,U)<<start
        expected[v]+=1
    for v,e in enumerate(expected):
        mass=1
        for f in F:
            z=restrict(v,f[0])
            mass*=f[1][z] if f[2]==2 else leaf_ok(f,z)
        assert mass<<free==e
    return len(expected)

def main():
    rng=Random(20261214);cases=0
    for n in range(9):
        for t in (0,1,4,8):
            for _ in range(8):
                c=Circuit(n)
                for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                expected=brute(c)
                z,x,s=solve_conditional(c);assert z==expected and (x is None)==(z==0)
                # A different admissible bank, including raw-free gates.
                order=list(range(t));rng.shuffle(order);bank=[];mask=0
                for j in order:
                    deps=(c.gates[j][0]|c.gates[j][1])>>(n+1)
                    if deps&mask or any(((c.gates[k][0]|c.gates[k][1])>>(n+1))>>j&1 for k in bank):continue
                    if rng.randrange(2):bank.append(j);mask|=1<<j
                z,x,s=solve_hybrid(c,bank=bank);assert z==expected and (x is None)==(z==0)
                cases+=1
    print("PASS",cases,"random circuits with two different bank selections",flush=True)
    cells=0
    for _ in range(64):
        n=rng.randrange(6);t=rng.randrange(6);c=Circuit(n)
        for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
        c.out=rng.getrandbits(n+t+1)
        cells+=reduced_histogram(c,choose_conditional_bank(c))
    print("PASS 64 exact reduced-assignment histograms",cells,"cells",flush=True)
    for h,k in ((1,2),(2,2),(3,2),(1,3),(3,3),(7,3),(7,4),(7,5),(15,5)):
        c,bank=fixture(h,k,rng);assert choose_conditional_bank(c)==bank
        z,x,s=solve_conditional(c)
        assert z==reference(h,k) and z>0 and x is not None
        assert s["groups"]==h and s["max_incoming"]==1 and s["max_response"]==3
        assert s["private_rank"]==h*k*k
        if c.n<=16:assert z==brute(c)
        if h<=3 and k<=3:
            zz,xx,old=solve_hybrid(c,separator_cap=16)
            assert zz==z
            print("RAW-ONLY",h,k,old,flush=True)
        print("CONDITIONAL",h,k,c.n,len(c.gates),s,flush=True)
    for k in (2,3):
        for s in (0,1):
            W=[0]*4
            for x in range(1<<(k*k)):
                y=x^(((1<<(k*k))-1) if s else 0)
                P=sum(((y>>u)&(y>>v)&1) for u,v in grid_edges(k))&1
                R=(y&1)&(s^1)
                W[P+2*R]+=1
            assert W==local_distribution(k,s)
        print("LOCAL",k,local_distribution(k,0),local_distribution(k,1),flush=True)
    for h in (1,2,4,8,16,32):
        c,bank=shared(h,rng);assert choose_conditional_bank(c)==bank
        z,x,s=solve_conditional(c)
        assert z==shared_reference(h) and s["private_rank"]==2*h and s["max_response"]<=6
        if c.n<=13:assert z==brute(c)
        print("SHARED",h,c.n,s,flush=True)
    for h in (1,2,4):
        c,bank=shared(h,rng,raw_tail=True)
        assert choose_conditional_bank(c)!=bank
        z,x,s=solve_conditional(c)
        zz,xx,ss=solve_hybrid(c,bank=bank)
        assert z==zz==shared_reference(h,True)==brute(c)
    print("PASS selector negative control and explicit admissible bank",flush=True)
    c,bank=shared(2,rng,expose_y=False)
    F,D,L,records,free,calls=build(c,bank=bank)
    assert len(records)==1 # shared but unexposed y forces a common group
    z,x,st=solve_hybrid(c,bank=bank)
    assert z==shared_reference(2,expose_y=False)==brute(c)
    print("PASS unexposed common raw form merges regions",st,flush=True)
    c,_=fixture(1,2,rng)
    try:build(c,bank=[0,1])
    except ValueError:pass
    else:raise AssertionError("internal dependency")
    try:solve_conditional(c,response_cap=2)
    except OverflowError:pass
    else:raise AssertionError("response cap")
    print("PASS conditional replay",flush=True)
if __name__=="__main__":main()
