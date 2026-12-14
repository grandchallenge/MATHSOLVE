"""Exact scheduling controls, including a connected tree of quadratic banks."""
from random import Random
from time import perf_counter
from affine_continuation_sat import Circuit
from conditional_layer_sat import Unsupported
from local_live_boundary_sat import solve_local
from scheduled_live_sat import candidates, profile, solve_scheduled


def fixture(h,r,rng,dense=True):
    # Each branch uses r+1 shared path bits and 2r fresh private bits.
    n=h*(3*r+1)
    X=[1<<(i+1) for i in range(n)]
    if dense:
        for _ in range(8*n):
            i,j=rng.sample(range(n),2)
            X[i]^=X[j]
    c=Circuit(n);terminals=[]
    for i in range(h):
        off=i*(3*r+1);s=X[off:off+r+1];p=0
        for j in range(r):
            a,b=X[off+r+1+2*j:off+r+3+2*j]
            p=c.AND(a^p,b)^c.AND(s[j]^p,s[j+1])
        terminals.append(p)
    # A connected gate graph; weak-component scheduling alone cannot help.
    while len(terminals)>1:
        terminals=[c.AND(terminals[j],terminals[j+1])
                   for j in range(0,len(terminals)-1,2)]+(
                      terminals[-1:] if len(terminals)%2 else [])
    c.out=terminals[0]
    return c


def reference(h,r):
    # Exact independent branch recurrence in the known unmasked coordinates.
    d={(0,0):1,(0,1):1}
    for _ in range(r):
        e={}
        for (p,s),m in d.items():
            for a in (0,1):
                for b in (0,1):
                    for t in (0,1):
                        z=((a^p)&b)^((s^p)&t)
                        e[z,t]=e.get((z,t),0)+m
        d=e
    assert sum(d.values())==1<<(3*r+1)
    return sum(v for (p,s),v in d.items() if p)**h


def brute(c):
    return sum(c.evaluate(x) for x in range(1<<c.n))


def summarize(s):
    return {k:v for k,v in s.items() if k!="plans"}


def main():
    rng=Random(20261214)
    cases=positive=plans=0
    for n in range(7):
        for t in (0,1,3,6):
            for _ in range(4):
                c=Circuit(n)
                for j in range(t):
                    c.AND(rng.getrandbits(n+j+1),rng.getrandbits(n+j+1))
                c.out=rng.getrandbits(n+t+1)
                z,x,s=solve_scheduled(c,cap=12)
                assert z==brute(c) and (x is None)==(z==0)
                assert z==solve_local(c,cap=12)[0]
                if x is not None:
                    assert c.evaluate(x)
                    positive+=1
                # All discovered schedules must agree, not only the selected one.
                for name,G in candidates(c):
                    p=profile(c,G)
                    if p["width"]<=12:
                        zz,xx,ss=solve_local(c,12,G)
                        assert zz==z and (xx is None)==(z==0)
                        assert ss["width"]==p["width"]
                        plans+=1
                cases+=1
    print("EXHAUSTIVE",cases,"positive",positive,"all_plan_checks",plans,flush=True)
    c=Circuit(2);a=c.AND(2,4);c.out=c.AND(a,2)
    for G in (((1,),(0,)),((0,1),),((0,),),((0,),(0,))):
        try:solve_local(c,12,G)
        except ValueError:pass
        else:raise AssertionError("invalid schedule accepted")
    print("INVALID_SCHEDULES_REJECTED",4,flush=True)
    for h,r in ((1,3),(2,2),(4,2),(8,2),(16,3),(32,3)):
        c=fixture(h,r,rng)
        ref=reference(h,r)
        t=perf_counter();z,x,s=solve_scheduled(c,cap=12);dt=perf_counter()-t
        assert z==ref and c.evaluate(x)
        assert s["width"]<=(h-1).bit_length()+2
        if c.n<=16:assert z==brute(c)
        depth=s["plans"]["depth"]
        assert s["work_proxy"]<=depth["work_proxy"] or depth["width"]>12
        print("TREE",h,r,c.n,len(c.gates),"new_sec",round(dt,6),
              "count",z,"new",summarize(s),
              "depth_width",depth["width"],"depth_proxy",depth["work_proxy"],
              flush=True)
        if depth["width"]<=12:
            t=perf_counter();zz,xx,old=solve_local(c,cap=12);do=perf_counter()-t
            assert zz==z and c.evaluate(xx)
            print("DEPTH_MATCH","sec",round(do,6),old,flush=True)
        else:
            try:solve_local(c,cap=12)
            except Unsupported:pass
            else:raise AssertionError("depth cap should reject")
    print("PASS costed schedule replay",flush=True)


if __name__=="__main__":
    main()
