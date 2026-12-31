"""Higher-order and multi-direction boundary discovery regression."""
from random import Random
from affine_continuation_sat import Circuit,basis,reduce_coset
from affine_continuation_sat_replay import brute,dense_basis
from hybrid_quadratic_sat import choose_conditional_bank,find_private_groups,solve_hybrid
from active_boundary_sat import candidate,span_candidates,solve_span_active,plan
from active_boundary_sat_replay import ternary,ternary_ref,fibre_check
from conditional_quadratic_sat_replay import signed_quadratic

def fixture(h,l,r,rng):
    n=2+r+h*l;c=Circuit(n);X=dense_basis(n,rng)
    state=c.AND(*X[:2]);Y=X[2:2+r];bank=[]
    for i in range(h):
        A=X[2+r+i*l:2+r+(i+1)*l];P=par=0
        for a in A:par^=a
        for a,b in zip(A,A[1:]):
            bank.append(len(c.gates));P^=c.AND(a^state,b^state)
        R=[]
        for y in Y:
            bank.append(len(c.gates));R.append(c.AND(par^y,state^1))
        state=c.AND(state^P,R[0]^1)
        for q in R[1:]:state=c.AND(state,q^1)
    c.out=state
    return c,bank,tuple(v>>1 for v in Y)

def reference(h,l,r):
    edges=list(zip(range(l-1),range(1,l)))
    W=[]
    for s in (0,1):
        lin=0
        for a,b in edges:
            if s:lin^=(1<<a)|(1<<b)
        const=s*((l-1)&1)
        v=[1<<l, signed_quadratic(l,edges,lin,const),0,
           signed_quadratic(l,edges,lin^((1<<l)-1),const)]
        W.append([sum((-1 if (i&z).bit_count()&1 else 1)*q
                      for i,q in enumerate(v))//4 for z in range(4)])
    total=0
    for y in range(1<<r):
        D=[3,1]
        for _ in range(h):
            E=[0,0]
            for s in (0,1):
                for z,m in enumerate(W[s]):
                    p=z&1;par=z>>1
                    out=(p^s)&int(s==1 or y==( ((1<<r)-1) if par else 0))
                    E[out]+=D[s]*m
            D=E
        total+=D[1]
    return total

def check(c,bank,Y):
    L,*_=find_private_groups(c,bank)
    expected=basis(reduce_coset(y,L) for y in Y)
    S,tests=span_candidates(c,bank)
    assert any(len(v)==len(expected)==len(basis(v+expected)) for v in S)
    z,x,s,d=solve_span_active(c,bank=bank)
    assert s["transitions"]==d["selected"]["transitions"]
    assert s["gauss_calls"]<=d["selected"]["count_calls"]+d["selected"]["witness_bound"]
    return z,x,s,d

def padded(h,rng):
    c,b,y=ternary(h,rng);p=2*h
    d=Circuit(c.n+2*p);out=0
    for i in range(p):out^=d.AND(1<<(c.n+2*i+1),1<<(c.n+2*i+2))
    low=(1<<(c.n+1))-1
    def lift(a):return (a&low)|((a&~low)<<(3*p))
    for a,v in c.gates:d.AND(lift(a),lift(v))
    d.out=out^lift(c.out)
    bank=list(range(p))+[p+j for j in b]
    odd=(4**p-2**p)//2;even=4**p-odd
    z=ternary_ref(h)
    return d,bank,y,z*even+((1<<c.n)-z)*odd

def interleaved(h,rng):
    # All private path products first, then the shared-row products.
    # The useful span is never visible in the first half of the bank.
    c=Circuit(1+3*h);X=dense_basis(c.n,rng);y=X[0];P=[];R=[];bank=[]
    for i in range(h):
        a,b,v=X[1+3*i:4+3*i]
        bank.extend((len(c.gates),len(c.gates)+1))
        P.append(c.AND(a,b)^c.AND(b,v))
    for i in range(h):
        a,b,v=X[1+3*i:4+3*i]
        bank.append(len(c.gates));R.append(c.AND(a^b^v^y,1))
    state=0
    for p,r in zip(P,R):state=c.AND(state^p,r^1)
    c.out=state
    return c,bank,y>>1


def interleaved_ref(h):
    total=0
    for y in (0,1):
        D=[1,0]
        for _ in range(h):
            E=[0,0]
            for s in (0,1):
                for a in (0,1):
                    for b in (0,1):
                        for v in (0,1):
                            E[(s^(a&b)^(b&v))&(1^a^b^v^y)]+=D[s]
            D=E
        total+=D[1]
    return total

def main():
    rng=Random(20261215);cells=0
    for n in range(7):
        for _ in range(16):
            c=Circuit(n)
            for j in range(rng.randrange(7)):
                c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
            c.out=rng.getrandbits(n+len(c.gates)+1)
            z,x,s,d=solve_span_active(c)
            assert z==brute(c) and (x is None)==(z==0)
            if n<=4:
                # Arbitrary promotion, not only the discovered proposal.
                P=tuple(v for v in (rng.getrandbits(n),rng.getrandbits(n)) if v)
                cells+=fibre_check(c,choose_conditional_bank(c),P)
    print("PASS 112 random counts/witnesses, promoted fibre cells",cells,flush=True)
    for h in (2,3,4,8,16,32):
        c,b,y=ternary(h,rng);assert candidate(c,b)[0]==0
        z,x,s,d=check(c,b,(y,))
        assert z==ternary_ref(h) and d["promoted_rank"]==1
        if c.n<=13:assert z==brute(c)
        print("TRIPLE",h,c.n,len(c.gates),"rank",d["promoted_rank"],s,"pair",d["pair_tests"],"span",d["span_tests"],"rank tests",d["candidate_rank_tests"],flush=True)
    for h,l,r in ((2,3,1),(3,3,2),(4,4,2),(8,5,2),(8,9,1),(8,9,3),(16,8,2)):
        c,b,Y=fixture(h,l,r,rng);assert choose_conditional_bank(c)==b
        z,x,s,d=check(c,b,Y)
        assert z==reference(h,l,r)
        if c.n<=16:assert z==brute(c)
        # The full shared span is a feasible candidate, not necessarily the
        # cheapest one: the midpoint may expose another private direction.
        exact=plan(c,b,Y,chronological=True)
        assert d["selected"]["score"]<=exact["score"]
        assert s["max_response"]<=12 and s["width"]<=12
        print("JOINT",h,l,r,c.n,len(c.gates),s,"chosen rank",d["promoted_rank"],"base",d["plans"][0]["response"],"rank tests",d["candidate_rank_tests"],"cuts",d["candidate_cut_tests"],flush=True)
    for h in (4,8,16):
        c,b,y,expected=padded(h,rng)
        assert not candidate(c,b)[0]
        z,x,s,d=check(c,b,(y,))
        assert z==expected and d["promoted_rank"]==1
        print("PADDED",h,c.n,len(c.gates),s,"span tests",d["span_tests"],flush=True)
    # Explicitly compare a single common direction to joint promotion.
    c,b,Y=fixture(8,5,2,rng)
    single=plan(c,b,(Y[0],))
    joint=plan(c,b,Y)
    assert single["response"]>12 and joint["response"]<=6
    print("RANK ONE LIMIT",single["response"],joint["response"],flush=True)
    for h in (4,8,16):
        c,b,y=interleaved(h,rng)
        assert not candidate(c,b)[0]
        S,tests=span_candidates(c,b)
        assert all(reduce_coset(y,v) for v in S)
        z,x,s=solve_hybrid(c,bank=b,promoted=(y,))
        assert z==interleaved_ref(h)
        if h==4:assert z==brute(c)
        print("ORDER MISS",h,"proposal ranks",[len(v) for v in S],
              "explicit response",s["max_response"],flush=True)
    print("PASS joint span replay",flush=True)
if __name__=="__main__":main()
