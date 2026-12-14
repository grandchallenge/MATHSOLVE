"""Costed, automatically discovered legal schedules for local live responses.

All schedules are checked against actual gate dependencies and raw/gate cut
ranks. Selection uses a proved work proxy, not a prediction of wall time.
The predecessor remains the default for solve_local(c).
"""
from affine_continuation_sat import basis
from relational_separator_sat import intersection
from conditional_layer_sat import indices, Unsupported
from local_live_boundary_sat import solve_local


def history(c):
    n,t=c.n,len(c.gates)
    low=(1<<n)-1
    deps=[];depth=[]
    for j,(a,b) in enumerate(c.gates):
        if not (0<=a<1<<(n+1+j) and 0<=b<1<<(n+1+j)):
            raise ValueError("nontriangular gate")
        ds=tuple(indices((a|b)>>(n+1)))
        deps.append(ds)
        depth.append(1+max((depth[k] for k in ds),default=-1))
    if not 0<=c.out<1<<(n+1+t):
        raise ValueError("invalid output")
    return deps,depth,tuple(indices(c.out>>(n+1)))


def depth_groups(order,depth):
    result=[]
    for j in order:
        if not result or depth[result[-1][0]]!=depth[j]:
            result.append([])
        result[-1].append(j)
    return tuple(tuple(G) for G in result)


def dfs_order(deps,roots,reverse=False):
    """Iterative dependency-first DFS, including gates outside output cone."""
    t=len(deps);done=set();out=[]
    tail=range(t-1,-1,-1) if reverse else range(t)
    for root in list(sorted(roots,reverse=reverse))+list(tail):
        if root in done:
            continue
        stack=[(root,False)]
        while stack:
            j,expanded=stack.pop()
            if j in done:
                continue
            if expanded:
                assert all(k in done for k in deps[j])
                done.add(j);out.append(j)
            else:
                stack.append((j,True))
                stack.extend((k,False) for k in sorted(deps[j],reverse=not reverse)
                             if k not in done)
    assert len(out)==t
    return out


def component_order(deps,depth,reverse=False):
    """Process weak gate-dependency components one at a time."""
    parent=list(range(len(deps)))
    def root(j):
        while parent[j]!=j:
            parent[j]=parent[parent[j]];j=parent[j]
        return j
    for j,ds in enumerate(deps):
        for k in ds:
            parent[root(j)]=root(k)
    groups={}
    for j in range(len(deps)):
        groups.setdefault(root(j),[]).append(j)
    order=[]
    for G in sorted(groups.values(),key=min,reverse=reverse):
        order.extend(sorted(G,key=lambda j:(depth[j],j)))
    return order


def candidates(c):
    deps,depth,roots=history(c)
    raw=[("depth",sorted(range(len(deps)),key=lambda j:(depth[j],j))),
         ("dfs-forward",dfs_order(deps,roots)),
         ("dfs-reverse",dfs_order(deps,roots,True)),
         ("component-forward",component_order(deps,depth)),
         ("component-reverse",component_order(deps,depth,True))]
    seen=set()
    for name,order in raw:
        G=depth_groups(order,depth)
        if G not in seen:
            seen.add(G)
            yield name,G


def profile(c,stages):
    """Exact cut sizes without computing any response or enumerating states."""
    deps,depth,roots=history(c)
    if any(not G for G in stages) or sorted(j for G in stages for j in G)!=list(range(len(deps))):
        raise ValueError("invalid schedule partition")
    n=c.n;low=(1<<n)-1
    rows=[[a for j in G for a in c.gates[j]] for G in stages]+[[c.out]]
    P=[basis((a>>1)&low for a in R) for R in rows]
    suffix=[()]*(len(P)+1)
    for i in reversed(range(len(P))):
        suffix[i]=basis(P[i]+suffix[i+1])
    seen=0;pref=();widths=[0];raws=[0];gates=[0];fresh=[]
    for i in range(len(rows)):
        G=stages[i] if i<len(stages) else ()
        if any(not (seen>>k&1) for j in G for k in deps[j]):
            raise ValueError("schedule dependency violation")
        pref2=basis(pref+P[i])
        fresh.append(len(pref2)-len(pref))
        seen|=sum(1<<j for j in G)
        B=intersection(pref2,suffix[i+1])
        U=basis((a>>(n+1))&seen for R in rows[i+1:] for a in R)
        br,gr=len(B),len(U)
        if i==len(stages):
            assert br==gr==0
            gr=1
        raws.append(br);gates.append(gr);widths.append(br+gr)
        pref=pref2
    joins=[a+b for a,b in zip(widths,widths[1:])]
    # Counts response entries, initial character compilations, and a
    # worst-case one-witness reconstruction; polynomial factors suppressed.
    work=sum((1<<j)+((1+m)<<w) for j,m,w in zip(joins,fresh,widths[1:]))
    return dict(width=max(widths),join_width=max(joins),work_proxy=work,
                raw_width=max(raws),gate_width=max(gates),stages=len(rows),
                acquired_rank=sum(fresh),widths=widths)


def solve_scheduled(c,cap=12):
    """Choose the least upper-work proxy among feasible discovered plans."""
    plans=[(name,G,profile(c,G)) for name,G in candidates(c)]
    feasible=[(name,G,p) for name,G,p in plans if p["width"]<=cap]
    if not feasible:
        raise Unsupported("no discovered schedule meets live interface cap")
    name,G,p=min(feasible,key=lambda x:(x[2]["work_proxy"],x[2]["width"],x[0]))
    count,x,stats=solve_local(c,cap,G)
    assert all(stats[k]==p[k] for k in ("width","join_width","raw_width","gate_width","acquired_rank"))
    stats.update(schedule=name,work_proxy=p["work_proxy"],
                 plans={k:v for k,_,v in plans})
    return count,x,stats
