"""Rank-one active boundary promotion, with polynomial structural plan scoring.

Never build an exponential response table for a rejected plan.
Default integrated solver and all previous public entry points unchanged.
"""
from collections import Counter
from itertools import combinations
from affine_continuation_sat import basis, reduce_coset
from relational_separator_sat import intersection, greedy_tree, tree_leaves, balanced
from hybrid_quadratic_sat import build, find_private_groups, choose_conditional_bank, solve_hybrid


def candidate(c, bank):
    L,_,_,_,raw=find_private_groups(c,bank)
    Q=list(dict.fromkeys(reduce_coset(a,L) for j in bank for a in raw[j]))
    Q=[v for v in Q if v]
    multiplicity=Counter(a^b for a,b in combinations(Q,2))
    # Dict insertion order is original operand order, not numerical mask order.
    # A repeated quotient difference is evidence of a shared relation, not proof.
    v,m=max(multiplicity.items(),key=lambda item:item[1],default=(0,0))
    return v if m>=2 else 0, m, len(Q)*(len(Q)-1)//2


def plan(c,bank,promoted,chronological=False,return_tree=False):
    F,D,L,records,free,calls=build(c,bank=bank,promoted=promoted,structure_only=True)
    assert calls==0
    if chronological:
        others=[j for j in range(len(c.gates)) if j not in set(bank)]
        positions=[max(rec[0]) for rec in records]+others+[len(c.gates)]
        tree=balanced(sorted(range(len(F)),key=positions.__getitem__))
        work=0
    else:
        tree,work=greedy_tree(F)
    spans=[basis(f[0]) for f in F]
    A=max((len(rec[-2]) for rec in records),default=0)
    width=join=transitions=cuts=0
    def go(T):
        nonlocal width,join,transitions,cuts
        ids=set(tree_leaves(T))
        V=basis(v for i in ids for v in spans[i])
        B=intersection(V,basis(v for i,R in enumerate(spans) if i not in ids for v in R))
        cuts+=1;width=max(width,len(B))
        if isinstance(T,int):
            transitions+=1<<len(V)
        else:
            S=basis(go(T[0])+go(T[1]))
            join=max(join,len(S));transitions+=1<<len(S)
        return B
    go(tree)
    count_calls=sum(1<<len(rec[-2]) for rec in records)
    witness_calls=sum((len(V)-d+1)*(1<<len(U)) for _,V,d,U,*_ in records)
    # Explicit upper bound on enumerated work units, not elapsed time.
    # Rank/score computation is polynomial; charge it even for rejected plans.
    score=transitions+count_calls+witness_calls
    report=dict(response=A,width=width,join=join,score=score,
                count_calls=count_calls,witness_bound=witness_calls,transitions=transitions,
                rank_tests=work,cut_tests=cuts,groups=len(records),factors=len(F),retained_raw=len(L),tree_kind='chronological' if chronological else 'greedy')
    return (report,tree) if return_tree else report


def solve_active(c,response_cap=12,separator_cap=12,bank=None):
    if bank is None:bank=choose_conditional_bank(c)
    bank=tuple(bank)
    v,m,pairs=candidate(c,bank)
    base,base_tree=plan(c,bank,(),return_tree=True)
    trial=trial_tree=chron=None
    feasible=lambda p:p["response"]<=response_cap and p["width"]<=separator_cap
    rank_tests=base["rank_tests"];cut_tests=base["cut_tests"]
    if v:
        trial,trial_tree=plan(c,bank,(v,),return_tree=True)
        chron,chron_tree=plan(c,bank,(v,),chronological=True,return_tree=True)
        rank_tests+=trial["rank_tests"]+chron["rank_tests"]
        cut_tests+=trial["cut_tests"]+chron["cut_tests"]
        if feasible(chron) and (not feasible(trial) or chron["score"]<trial["score"]):
            trial,trial_tree=chron,chron_tree
    promote=bool(trial and feasible(trial) and (not feasible(base) or trial["score"]<base["score"]))
    chosen=(v,) if promote else ()
    # The exact scored tree is used, without a second greedy search.
    z,x,stats=solve_hybrid(c,response_cap,separator_cap,bank,promoted=chosen,
                          tree=trial_tree if promote else base_tree)
    report=dict(promoted_rank=int(promote),pair_tests=pairs,candidate_multiplicity=m,
                candidate_rank_tests=rank_tests,candidate_cut_tests=cut_tests,
                base_plan=base,trial_plan=trial,chronological_trial=chron)
    return z,x,stats,report


def span_candidates(c,bank):
    """Global and component-local separated samples; no subset search."""
    L,_,groups,_,raw=find_private_groups(c,bank)
    Q={j:tuple(reduce_coset(a,L) for a in raw[j]) for j in bank}
    proposals=[];tests=0
    def sample(ids,div):
        nonlocal tests
        k=len(ids)//div
        if not k:return ()
        A=basis(v for j in ids[:k] for v in Q[j])
        B=basis(v for j in ids[-k:] for v in Q[j])
        tests+=1
        return intersection(A,B)
    def add(S):
        if S and not any(len(S)==len(T)==len(basis(S+T)) for T in proposals):
            proposals.append(S)
    for div in (2,3):
        add(sample(bank,div))
        # Existing quotient components occupy disjoint coordinate spans.
        # Jointly propose the sampled directions in all of them.
        if len(groups)>1:
            add(basis(v for G in groups for v in sample(G,div)))
    return proposals,tests


def solve_span_active(c,response_cap=12,separator_cap=12,bank=None):
    """Costed portfolio: baseline, repeated pair, joint sampled span.

    Every candidate is scored without constructing its exponential tables.
    The retained tree is the exact scored tree. Original solve_active remains
    unchanged as a comparator.
    """
    bank=tuple(sorted(choose_conditional_bank(c) if bank is None else bank))
    v,m,pairs=candidate(c,bank)
    spans,span_tests=span_candidates(c,bank)
    proposals=list(dict.fromkeys([()]+([(v,)] if v else [])+spans))
    feasible=lambda p:p["response"]<=response_cap and p["width"]<=separator_cap
    chosen=None;rank_tests=cut_tests=0;reports=[]
    for P in proposals:
        for chron in (False,True):
            report,tree=plan(c,bank,P,chronological=chron,return_tree=True)
            rank_tests+=report["rank_tests"];cut_tests+=report["cut_tests"]
            reports.append(dict(promoted_rank=len(P),**report))
            if feasible(report):
                key=(report["score"],len(P))
                if chosen is None or key<chosen[0]:chosen=(key,P,report,tree)
    if chosen is None:raise OverflowError("no feasible sampled boundary plan")
    _,P,selected,tree=chosen
    z,x,stats=solve_hybrid(c,response_cap,separator_cap,bank,promoted=P,tree=tree)
    return z,x,stats,dict(promoted_rank=len(P),pair_tests=pairs,
        span_tests=span_tests,proposal_ranks=[len(v) for v in proposals],
        candidate_rank_tests=rank_tests,candidate_cut_tests=cut_tests,
        plans=reports,selected=selected)
