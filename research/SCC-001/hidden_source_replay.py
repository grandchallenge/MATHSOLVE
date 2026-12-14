"""Exact finite base certificates and normalized selector branch regression."""
from collections import Counter,defaultdict
from itertools import product
from random import Random

def rank(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return len(B)
def span(xs):
    S={0}
    for x in xs:S|={y^x for y in S}
    return S
def mask(xs):return sum(1<<i for i,x in enumerate(xs) if x)
def parity(x):return x.bit_count()&1

def base():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,ii,jj in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in ii for j in jj]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    vals=[mask(parity(a&x) for a in A) for x in range(64)];inv={v:i for i,v in enumerate(vals)};assert len(inv)==64
    P=Counter();C=[];fibres=0
    for q in range(1,64):
        U=[u for u in range(64) if vals[u]&vals[q] in inv];p=[inv[vals[u]&vals[q]] for u in U]
        P[rank(u for u in U if not vals[u]&vals[q]),rank(p)]+=1
        for u in U:
            for v in U:
                if not 0<u<v:continue
                qu,qv=inv[vals[u]&vals[q]],inv[vals[v]&vals[q]];L=span((q,u,v,qu,qv))
                if len(L)!=16:continue
                D=[span((q,qu^(z*u),qv^(z*v))) for z in (0,1)];cells=defaultdict(list)
                for b in B:cells[min(b^w for w in L)].append(b)
                assert all(not any(all(a^b in d for a in F for b in F) for d in D) for F in cells.values())
                C.append((q,u,v,qu,qv));fibres+=len(cells)
    assert P==Counter({(0,2):21,(0,3):4,(1,1):21,(1,2):9,(2,1):5,(2,2):1,(3,1):1,(5,1):1})
    assert len(C)==36 and fibres==144
    counts=Counter();n=0
    for q,u,v,qu,qv in C:
        L=span((q,u,v,qu,qv));Q,U,V=vals[q],vals[u],vals[v]
        for name,S in [('slab',Q),('slab',65535^Q)]+[('source',(U^(e*65535))|(V^(f*65535))) for e,f in product(range(2),repeat=2)]:
            D={a for a in range(64) if vals[a]&S in (0,S)};assert D<=L;counts[name,len(D)]+=1;n+=64
    assert counts==Counter({('slab',4):36,('slab',8):36,('source',1):72,('source',2):72})
    print('PASS base profiles',sum(P.values()),'rank-four cores',len(C),'bad fibres',fibres,'constant-support tests',n,'profile',sorted(counts.items()))
    return vals,C

def choose_pairs(B0,B1,q,V):
    # Choose basis in B1/<q>, keeping q visible. Pair the nonvisible generators first.
    def branch(B,base):
        visible=[x for x in B if x in V];b=list(base);out=[]
        for x in visible:
            if x not in span(b):b.append(x);out.append(x)
        for x in B:
            if x not in span(b):b.append(x);out.append(x)
        out.sort(key=lambda x:x in V)
        assert len(out)<=2
        return out+[0]*(2-len(out))
    a,b=branch(B0,[]),branch(B1,[q]);return a[0]^b[0],a[1]^b[1]

def branch_normalization():
    rng=Random(2026121401);tested=Counter();cases=0
    for N in (8,10,12):
      one=(1<<N)-1
      for _ in range(12000):
        q=rng.randrange(1,1<<(N-1))<<1;u,v=[rng.randrange(1<<(N-1))<<1 for _ in range(2)]
        K=span((q,u,v,q&u,q&v))
        if len(K)<16:continue
        # Random hyperplane of the actual core containing q, hence one hidden class.
        bas=[q]
        for a in K:
            if a not in span(bas):bas.append(a)
        coeff=rng.randrange(1,1<<(len(bas)-1))<<1
        V={0}
        for j,x in enumerate(bas):
            if not (coeff>>j&1):V|={t^x for t in V}
        pivot=next(j for j in range(len(bas)) if coeff>>j&1)
        for j,x in enumerate(bas):
            if j!=pivot and coeff>>j&1:V|={t^x^bas[pivot] for t in V}
        assert len(V)*2==len(K) and q in V
        B0=span(((one^q)&u,(one^q)&v));B1=span((q,q&u,q&v));U,T=choose_pairs(B0,B1,q,V)
        assert span((q,U,T,q&U,q&T))==K
        for z in (0,1):assert span((q,(q^(z*one))&U,(q^(z*one))&T))==span((q,(q^(z*one))&u,(q^(z*one))&v))
        t=(not B0<=V,not B1<=V);assert any(t)
        if all(t):assert U in V and T in V and q&U not in V and q&T in V
        else:assert U not in V and T in V and q&T in V
        tested[t]+=1;cases+=1
    assert len(tested)==3
    print('PASS branch re-pairing',cases,'profiles',sorted(tested.items()))


def gluing():
    vals,C=base();rng=Random(2026121402);N=256;one=(1<<N)-1
    banks=[[mask((v>>k)&1 for i in range(16) for j in range(16) for k in [i if t==0 else j]) for v in vals] for t in range(2)]
    V=span([bank[1<<k] for bank in banks for k in range(6)])
    def core(q,u,v):return [q,u,v,q&u,q&v]
    def Ds(q,u,v,z):return span((q,(q^(z*one))&u,(q^(z*one))&v))
    counts=Counter();saturated=Counter();checks=0
    for modes in (('O','O'),('O','H'),('H','H')):
      for _ in range(1600):
        local=[tuple(banks[i][a] for a in rng.choice(C)[:3]) for i in range(2)]
        c=rng.randrange(2);offset=[];S=[]
        for mode,(q,u,v) in zip(modes,local):
            e,f=(0,0) if c else (rng.randrange(2),rng.randrange(2));offset.append((e,f));S.append(q^(e*one) if mode=='O' else (u^(e*one))|(v^(f*one)))
        slabs=S[0]|S[1];h=(c*slabs)^(rng.getrandbits(N)&(one^slabs)&(one^1))
        if h in V:continue
        rows=[]
        for i,mode in enumerate(modes):
            q,u,v=local[i];e,f=offset[i]
            if mode=='O':
                Q,U,T=q,u^h,v;assert Q&U==(q&u)^(e*h)^(c*q)
            else:
                Q,U,T=q^h,u,v;assert Q&U==(q&u)^(c*u)^(e*h) and Q&T==(q&v)^(c*v)^(f*h)
            rows+=core(Q,U,T)
            for z in (0,1):
                proj=lambda a:a if a in V else a^h
                assert {proj(a) for a in Ds(Q,U,T,z)}==Ds(q,u,v,z^(c if mode=='H' else 0));checks+=1
        assert rank(rows)<=9
        counts[modes]+=1;saturated[modes]+=rank(rows)==9
    # Mixed product-hidden/source-hidden or selector-hidden: generate h=q_1(b+k),
    # with b constant on the prescribed slab of block 2. Retain all actual products.
    inv={v:i for i,v in enumerate(vals)};small=[]
    for q in range(1,64):
      U=[u for u in range(1,64) if vals[q]&vals[u] in inv]
      for u in U:
       for v in U:
        if u<v and rank((q,u,v,inv[vals[q]&vals[u]],inv[vals[q]&vals[v]]))==3:small.append((q,u,v))
    for mode in ('O','H'):
      candidates=[]
      for triple in [x[:3] for x in C]+small:
        q,u,v=triple;L=span((q,u,v,inv[vals[q]&vals[u]],inv[vals[q]&vals[v]]))
        for e,f in product(range(2),repeat=2):
            S=vals[q]^(e*65535) if mode=='O' else (vals[u]^(e*65535))|(vals[v]^(f*65535))
            for b in range(1,64):
                k=int(vals[b]&S==S)
                if vals[b]&S not in (0,S):continue
                candidates.append((triple,e,f,b,k,len(L)))
      assert candidates
      for _ in range(3000):
        triple,e,f,b,k,ell=rng.choice(candidates);q,u,v=[banks[0][a] for a in rng.choice(C)[:3]];Q,U,T=[banks[1][a] for a in triple];B=banks[1][b]
        h=q&(B^(k*one));assert h not in V
        raw1=(q,u^B,v);raw2=(Q,U^h,T) if mode=='O' else (Q^h,U,T)
        if mode=='O':assert Q&(U^h)==(Q&U)^(e*h)
        else:assert (Q^h)&U==(Q&U)^(e*h) and (Q^h)&T==(Q&T)^(f*h)
        assert q&(u^B)==(q&u)^(k*q)^h
        rows=core(*raw1)+core(*raw2);L1=span(core(q,u,v));L2=span(core(Q,U,T));assert len(L2)==ell
        if ell==16:assert B in L2
        assert rank(rows)<=9
        if rank(rows)==9:
            assert len(L1)==16
            assert span(rows)==span(list(L1)+list(L2)+[h,B]);saturated['P',mode]+=1
        # projection onto block 1 by evaluating at the second anchor, subtracting h first
        def proj(a):
            if a not in V:a^=h
            assert a in V
            return mask((a>>(16*i)&1) for i in range(16))
        def embed(a):return mask((a>>i&1) for i in range(16) for j in range(16))
        for z in (0,1):
            assert {embed(proj(a)) for a in Ds(*raw1,z)}==Ds(q,u,v,z)
            assert {proj(a) for a in Ds(*raw2,z)}=={0};checks+=2
        counts['P',mode]+=1
    assert all(counts.values()) and saturated['P','O'] and saturated['P','H']
    print('PASS hidden gluing fixtures',sum(counts.values()),'fixed-bit projections',checks,'mode counts',sorted(counts.items()),'rank-nine fixtures',sorted(saturated.items()))

if __name__=='__main__':
    assert __debug__;branch_normalization();gluing()
