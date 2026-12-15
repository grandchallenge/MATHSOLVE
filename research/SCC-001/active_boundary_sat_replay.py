"""Independent exact regression of active promotion, including a structural miss."""
import json
from random import Random
from affine_continuation_sat import Circuit
from affine_continuation_sat_replay import brute,dense_basis
from conditional_quadratic_sat_replay import shared,shared_reference
from hybrid_quadratic_sat import build,solve_hybrid,choose_conditional_bank
from relational_separator_sat import restrict,leaf_ok
from active_boundary_sat import candidate,plan,solve_active


def fibre_check(c,bank,promoted):
    F,D,L,records,free,_=build(c,bank=bank,promoted=promoted)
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


def ternary(h,rng):
    # y is a three-row sum within each region, never a two-row difference.
    c=Circuit(5+2*h);X=dense_basis(c.n,rng)
    y=X[0];u=c.AND(X[1],X[2]);v=c.AND(X[3],X[4]);s=u^v
    bank=[]
    for i in range(h):
        a,b=X[5+2*i:7+2*i];bank.extend([len(c.gates),len(c.gates)+1])
        p=c.AND(a^s,b^u);r=c.AND(a^b^y^v,u)
        s=c.AND(s^p,r)
    c.out=s
    return c,bank,y>>1


def ternary_ref(h):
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
                                E[(s^((a^s)&(b^u)))&((a^b^y^v)&u)]+=D[s]
                    D=E
                total+=D[1]*(1 if u else 3)*(1 if v else 3)
    return total


def main():
    rng=Random(1652);cases=positive=promotions=cells=0
    for n in range(7):
        for _ in range(24):
            c=Circuit(n)
            t=rng.randrange(6)
            for j in range(t):c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
            c.out=rng.getrandbits(n+t+1)
            z,x,s,r=solve_active(c);assert z==brute(c) and (x is None)==(z==0)
            if z:assert c.evaluate(x);positive+=1
            promotions+=r["promoted_rank"];cases+=1
            extra=tuple(v for v in (rng.getrandbits(n),rng.getrandbits(n)) if v)
            bank=choose_conditional_bank(c)
            zz,xx,ss=solve_hybrid(c,bank=bank,promoted=extra)
            assert zz==z and (xx is None)==(zz==0)
            if zz:assert c.evaluate(xx)
            if cases<=60:cells+=fibre_check(c,bank,extra)
    print(json.dumps(dict(random_cases=cases,positive=positive,automatic_promotions=promotions,
                         explicit_promotion_comparisons=cases,weighted_fibre_cells=cells)),flush=True)
    for h in (1,2,3,4,8,16,32,64):
        c,b=shared(h,Random(1652+h),expose_y=False)
        assert choose_conditional_bank(c)==b
        z,x,s,r=solve_active(c);assert z==shared_reference(h,expose_y=False) and c.evaluate(x)
        assert r["base_plan"]["response"]==3*h+1
        if h>=2:
            assert r["promoted_rank"]==1 and s["groups"]==h
            assert s["max_response"]<=6 and s["width"]<=9
            assert r["chronological_trial"]["width"]<=9
            assert r["chronological_trial"]["join"]<=18
            assert s["transitions"]==r["trial_plan"]["transitions"]
        old=None
        if h<=3:
            zz,xx,old=solve_hybrid(c,bank=b);assert zz==z and c.evaluate(xx)
            assert old["transitions"]==r["base_plan"]["transitions"]
        if c.n<=15:assert z==brute(c)
        print(json.dumps(dict(family="hidden_pair",h=h,n=c.n,t=len(c.gates),count=str(z),
                              actual=s,discovery=r,baseline=old)),flush=True)
    for h in (2,4,16):
        c,b,y=ternary(h,Random(777+h))
        v,m,pairs=candidate(c,b);assert v==0 and m<=1
        base=plan(c,b,());trial=plan(c,b,(y,))
        assert base["groups"]==1 and trial["groups"]==h
        z,x,s=solve_hybrid(c,bank=b,promoted=(y,))
        assert z==ternary_ref(h) and c.evaluate(x)
        if c.n<=13:assert z==brute(c)
        if h>=4:
            try:solve_active(c,bank=b)
            except OverflowError:pass
            else:raise AssertionError("hidden ternary cap should reject")
        print(json.dumps(dict(family="hidden_triple",h=h,n=c.n,t=len(c.gates),
                              candidate_multiplicity=m,pairs=pairs,base_plan=base,explicit_plan=trial,actual=s)),flush=True)
    c,b=shared(2,Random(42),expose_y=True)
    z,x,s,r=solve_active(c);assert z==shared_reference(2) and c.evaluate(x)
    assert r["promoted_rank"]==0
    try:build(c,promoted=(1<<c.n,))
    except ValueError:pass
    else:raise AssertionError("invalid promotion")
    print("PASS existing exposed interface, invalid promotion, structural miss and exact active replay",flush=True)

if __name__=="__main__":main()
