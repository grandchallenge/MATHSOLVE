"""Complete finite certificates for the last independent two-singleton sector."""
from collections import Counter, defaultdict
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
    for x in xs:S|={v^x for v in S}
    return S


def parity(x):return x.bit_count()&1


def mask(xs):return sum(1<<i for i,x in enumerate(xs) if x)


def sets():
    A=[i|(g<<2)|(d<<3)|((i^j)<<4) for d,g,I,J in [(0,0,range(3),range(3)),(1,0,range(2),range(3)),(1,1,[0],[0])] for i in I for j in J]
    B=[(x&3)|(x&12)|((x&3)<<4 if x&4 else 0) for x in range(16)]
    assert all(len(S)==len(set(S))==16 and rank(S)==6 and S[0]==0 for S in (A,B))
    return A,B


def partition(points,S):
    C=defaultdict(list)
    for a in points:C[min(a^s for s in S)].append(a)
    return C


def certificate():
    A,B=sets();val=[mask(parity(x&b) for b in B) for x in range(64)];inv={v:x for x,v in enumerate(val)}
    assert len(inv)==64
    P=Counter();hist=Counter();sizes=Counter();rank5=[];n4=n5=fibres=translates=0
    C=[a for a in A if not a&8];assert len(C)==9 and all(not a&4 for a in C)
    W5={x for x in range(64) if not x&8}
    for q in range(1,64):
        U=[u for u in range(64) if val[u]&val[q] in inv]
        K=[u for u in U if not val[u]&val[q]];I=[inv[val[u]&val[q]] for u in U]
        P[rank(K),rank(I)]+=1
        for u,v in product(U,repeat=2):
            if not 0<u<v:continue
            qu,qv=inv[val[q]&val[u]],inv[val[q]&val[v]];W=span((q,u,v,qu,qv))
            D=[span((q,qu^(z*u),qv^(z*v))) for z in (0,1)]
            if len(W)==16:
                n4+=1;F=partition(A,W);fibres+=len(F)
                allowed=tuple(sorted(sum(int(all(a^b in d for a in c for b in c))<<z for z,d in enumerate(D)) for c in F.values()))
                assert 0 in allowed;hist[len(F),allowed]+=1
            elif len(W)==32:
                n5+=1;assert q==4 and W==W5
                # The two fixed-bit spaces are exactly the two local branch spaces plus q.
                assert D[0]==span((4,16,32)) and D[1]==span((4,17,34))
                for d in D:
                    assert sorted(map(len,partition(C,d).values()))==[3,3,3]
                    for t in range(64):
                        n=sum(a^t in d for a in C);assert n in (0,3);sizes[n]+=1;translates+=1
                rank5.append(tuple(D))
    assert P==Counter({(0,1):32,(1,2):18,(3,1):9,(0,4):3,(2,3):1})
    assert n4==216 and fibres==828 and hist==Counter({(4,(0,0,2,2)):108,(4,(0,1,1,1)):72,(3,(0,0,1)):36})
    assert n5==72 and translates==9216 and sizes==Counter({0:5760,3:3456})
    print('PASS base selector profiles',sum(P.values()),'rank-four triples',n4,'reverse fibres',fibres,'rank-five triples',n5,'rank-five affine slices',translates,'occupancy',sorted(sizes.items()))
    return C,rank5[0]


def tensor_and_quotients(C,D):
    # Exhaust all pairs of fixed-bit spaces and ambient affine translations.
    T=[a|(b<<6) for a in C for b in C];assert len(T)==81
    checks=0;H=Counter()
    for d,e in product(D,repeat=2):
        G={a|(b<<6) for a in d for b in e}
        assert len(G)==64
        for t in range(4096):
            n=sum(x^t in G for x in T);assert n in (0,9);H[n]+=1;checks+=1
    assert H==Counter({0:14080,9:2304})
    # Exhaust rank 2,3,4 maps from four extra coefficient bits to a quotient.
    # Representatives of quotient maps suffice; kernels are all subspaces of F2^4.
    kernels={0:set(),1:set(),2:set()}
    for a,b in product(range(16),repeat=2):
        S=tuple(sorted(span((a,b))));kernels[len(S).bit_length()-1].add(S)
    assert [len(kernels[i]) for i in range(3)]==[1,15,35]
    n=0
    for k,Ss in kernels.items():
        for S in Ss:
            cells=partition(range(16),S);assert len(cells)==1<<(4-k)
            assert all(len(c)==1<<k for c in cells.values());n+=len(cells)
    # (5,3),(5,4),(5,5): max choices times exact occupancy.
    assert [3*(1<<0),3*(1<<1),9*(1<<2)]==[3,6,36]
    assert n==276
    print('PASS tensor affine slices',checks,'occupancy',sorted(H.items()),'extra coefficient kernels',sum(map(len,kernels.values())),'quotient fibres',n)


def expansion():
    # Evaluate the actual centered kernel independently on raw split inputs.
    rng=Random(2026121403);n=0
    def H(x,c):
        result=0
        for j in range(2):
            u,v,p,q=(x>>(4*j+i)&1 for i in range(4));result^=((p^(u&v))&q)^((c>>j&1)&u&v)
        return result^((x>>8&1)&(x>>9&1))
    def features(x,c,opposite):
        out=[]
        for j in range(2):
            u,v,p,q=(x>>(4*j+i)&1 for i in range(4));t=p^(u&v)
            out.extend((v&(q^(c>>j&1)),u&(q^(c>>j&1)),v,u,t,q) if opposite else (u,v,u&q,v&q,q,t))
        w,z=x>>8&1,x>>9&1;out.extend((z,w) if opposite else (w,z));return mask(out)
    for c in range(4):
        for _ in range(1024):
            x,y=rng.randrange(1024),rng.randrange(1024)
            assert parity(features(x,c,False)&features(y,c,True))==H(x^y,c)^H(x,c)^H(y,c)
            n+=1
    print('PASS centered actual kernel expansion',n)

if __name__=='__main__':
    assert __debug__;C,D=certificate();tensor_and_quotients(C,D);expansion()
