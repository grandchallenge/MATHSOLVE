"""Exact private quadratic response factors, followed by relational contraction."""
from affine_continuation_sat import basis,reduce_coset,solve_image
from relational_separator_sat import intersection,coordinates,restrict,greedy_tree,contract_factors

def bits(v):
    while v:
        u=v&-v;yield u;v^=u

def toggle(S,v):
    if v in S:S.remove(v)
    else:S.add(v)

def product(A,B):
    P=set()
    for a in A:
        for b in B:toggle(P,a|b)
    return P

def affine(a):
    return ({0} if a&1 else set())|set(bits(a>>1))

def gauss(P,live):
    """Signed sum of a multilinear quadratic on live coordinates."""
    P=set(P);scale=1
    while True:
        pair=next((v for v in P if v.bit_count()==2),0)
        if not pair:break
        i=pair&-pair;j=pair^i
        P.remove(pair)
        A={v^i for v in P if v&i};B={v^j for v in P if v&j}
        P={v for v in P if not v&pair}^product(A,B)
        live^=pair;scale*=2
    if any(v for v in P):return 0
    return (-1 if 0 in P else 1)*scale*(1<<live.bit_count())

def fixed(P,mask,value):
    out=set()
    for v in P:
        if v&mask&~value:continue
        toggle(out,v&~mask)
    return out

def walsh(polys,n,mask=0,value=0):
    """All character sums for the joint vector of quadratic outputs."""
    ps=[fixed(p,mask,value) for p in polys]
    a=[]
    for k in range(1<<len(ps)):
        P=set()
        for i,p in enumerate(ps):
            if k>>i&1:P^=p
        a.append(gauss(P,((1<<n)-1)^mask))
    return a

def inverse(a):
    a=list(a);step=1
    while step<len(a):
        for i in range(0,len(a),2*step):
            for j in range(i,i+step):
                x,y=a[j],a[j+step];a[j]=x+y;a[j+step]=x-y
        step*=2
    assert all(v>=0 and v%len(a)==0 for v in a)
    return [v//len(a) for v in a]

def find_private_groups(c,bank=None,promoted=()):
    """Group a gate-independent bank by connected raw quotient support."""
    n=c.n;low=(1<<n)-1;t=len(c.gates)
    if bank is None:
        bank=[j for j,(a,b) in enumerate(c.gates) if (a|b)>>(n+1)==0]
    else:
        bank=sorted(bank)
        if len(set(bank))!=len(bank) or any(not 0<=j<t for j in bank):raise ValueError("invalid bank")
    bankmask=sum(1<<j for j in bank)
    if any(((c.gates[j][0]|c.gates[j][1])>>(n+1))&bankmask for j in bank):
        raise ValueError("bank contains internal gate dependency")
    bs=set(bank);other=[j for j in range(t) if j not in bs]
    rows=[a for j in other for a in c.gates[j]]+[c.out]
    L=basis((a>>1)&low for a in rows)
    promoted=tuple(promoted)
    if any(not isinstance(v,int) or not 0<v<=low for v in promoted):
        raise ValueError("invalid promoted raw form")
    L=basis(L+promoted)
    raw={j:tuple((a>>1)&low for a in c.gates[j]) for j in bank}
    quotient={j:tuple(reduce_coset(a,L) for a in raw[j]) for j in bank}
    # Choose original projected rows, not echelon vectors: row-reduced
    # vectors can mix independent components under dense coordinate changes.
    Q=[];E=()
    for j in bank:
        for a in quotient[j]:
            if reduce_coset(a,E):
                Q.append(a);E=basis(Q)
    Q=tuple(Q)
    parent=list(range(len(Q)))
    def root(i):
        while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
        return i
    support={}
    for j in bank:
        a,b=coordinates(Q,quotient[j])
        support[j]=tuple(i for i in range(len(Q)) if (a|b)>>i&1)
    for v in support.values():
        for i in v[1:]:parent[root(i)]=root(v[0])
    groups={}
    for j in bank:
        v=support[j];key=root(v[0]) if v else len(Q)+j
        groups.setdefault(key,[]).append(j)
    return L,other,list(groups.values()),rows,raw

def choose_conditional_bank(c):
    """Reverse greedy independent bank of gates with raw slopes.
    No expensive search; not a maximum-rank or minimum-cost guarantee.
    """
    blocked=0;bank=[];low=(1<<c.n)-1
    for j in reversed(range(len(c.gates))):
        a,b=c.gates[j]
        if blocked>>j&1 or not ((a|b)>>1)&low:continue
        bank.append(j)
        blocked|=(a|b)>>(c.n+1)
    return sorted(bank)

def build(c,response_cap=12,bank=None,promoted=(),structure_only=False):
    n=c.n;low=(1<<n)-1
    L,other,groups,rows,raw=find_private_groups(c,bank,promoted)
    F=[];records=[];nextbit=len(L)+len(other);total_calls=0
    gp={j:1<<(len(L)+i) for i,j in enumerate(other)}
    def retained_form(mask):
        return sum(v for j,v in gp.items() if mask>>j&1)
    for G in groups:
        P=basis(a for j in G for a in raw[j]);B=intersection(P,L)
        V=list(B);R=basis(V)
        for v in P:
            if reduce_coset(v,R):V.append(v);R=basis(V)
        V=tuple(V);d=len(B);r=len(V)
        mask=sum(1<<j for j in G)
        U=basis((a>>(n+1))&mask for a in rows);b=len(U)
        C=basis(a>>(n+1) for j in G for a in c.gates[j])
        h=len(C);boundary=d+h
        if not structure_only and boundary+b>response_cap:raise OverflowError("quadratic response cap")
        def local_form(raw_coord,gate_mask,const):
            # raw boundary, incoming gate forms, private raw coordinates.
            v=(raw_coord&((1<<d)-1))|((raw_coord>>d)<<(d+h))
            v|=solve_image(C,gate_mask)<<d
            return (v<<1)|const
        gatepoly={}
        for j in G:
            a,v=c.gates[j]
            aa,bb=coordinates(V,raw[j])
            gatepoly[j]=product(affine(local_form(aa,a>>(n+1),a&1)),affine(local_form(bb,v>>(n+1),v&1)))
        polys=[]
        for u in U:
            p=set()
            for j in G:
                if u>>j&1:p^=gatepoly[j]
            polys.append(p)
        forms=coordinates(L,B)+tuple(retained_form(v) for v in C)+tuple(1<<(nextbit+i) for i in range(b))
        weights=[]
        if not structure_only:
            weights=[0]*(1<<(boundary+b))
            for y in range(1<<boundary):
                a=inverse(walsh(polys,r+h,(1<<boundary)-1,y));total_calls+=1<<b
                assert sum(a)==1<<(r-d)
                for z,count in enumerate(a):weights[y|(z<<boundary)]=count
        F.append((forms,tuple(weights),2))
        records.append((G,V,d,U,tuple(polys),nextbit,forms,C))
        nextbit+=b
    def read(a):
        z=solve_image(L,(a>>1)&low);g=a>>(n+1)
        for G,V,d,U,polys,start,forms,C in records:
            mask=sum(1<<j for j in G)
            z^=solve_image(U,g&mask)<<start
        for j,v in gp.items():
            if g>>j&1:z^=v
        return z
    for j in other:
        a,b=c.gates[j];F.append(((read(a),read(b),gp[j]),(a&1,b&1,0),0))
    F.append(((read(c.out),),(c.out&1,),1))
    D=nextbit
    free=n-len(L)-sum(len(V)-d for _,V,d,*_ in records)
    assert free>=0
    return F,D,L,records,free,total_calls

def solve_hybrid(c,response_cap=12,separator_cap=12,bank=None,promoted=(),tree=None):
    F,D,L,records,free,calls=build(c,response_cap,bank,promoted)
    tr,work=greedy_tree(F) if tree is None else (tree,0)
    count,z,stats=contract_factors(F,D,tr,cap=separator_cap,leaf_cap=max(3,response_cap))
    stats.update(rank_tests=work,gauss_calls=calls,groups=len(records),
                 reduced_factors=len(F),private_rank=sum(len(V)-d for _,V,d,*_ in records),
                 max_response=max((d+len(U)+len(C) for _,V,d,U,_,_,_,C in records),default=0),
                 max_incoming=max((len(rec[-1]) for rec in records),default=0),
                 eliminated_gates=sum(len(rec[0]) for rec in records))
    if not count:return 0,None,stats
    forms=list(L);values=z&((1<<len(L))-1)
    for G,V,d,U,polys,start,fs,C in records:
        h=len(C);boundary=d+h
        y=restrict(z,fs)&((1<<boundary)-1)
        target=(z>>start)&((1<<len(U))-1)
        mask=(1<<boundary)-1;v=y
        for i in range(boundary,len(V)+h):
            mask|=1<<i
            a=inverse(walsh(polys,len(V)+h,mask,v));calls+=1<<len(U)
            if not a[target]:v|=1<<i
        assert inverse(walsh(polys,len(V)+h,mask,v))[target]==1
        calls+=1<<len(U)
        raw_value=(v&((1<<d)-1))|((v>>boundary)<<d)
        values|=raw_value<<len(forms);forms.extend(V)
    cols=tuple(sum(((f>>i)&1)<<j for j,f in enumerate(forms)) for i in range(c.n))
    x=solve_image(cols,values)
    assert c.evaluate(x)==1
    stats["gauss_calls"]=calls
    return count<<free,x,stats

def solve_conditional(c,response_cap=12,separator_cap=12):
    """Use local upstream-conditioned responses, not global branch enumeration."""
    return solve_hybrid(c,response_cap,separator_cap,bank=choose_conditional_bank(c))
