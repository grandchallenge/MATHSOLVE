"""Exact necessary-envelope restoration and signed-cell exclusion."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import tempfile

def bit(a,u):
    return ((u&(a>>1)).bit_count()&1)^(a&1)

def parse(line):
    x=list(map(int,line.split()[1:]))
    n,m,b,w,l=x[:5]
    a=tuple(x[5:5+n]);p=x[5+n:6+2*n];i=6+2*n
    I=x[i:i+m];u=tuple(x[i+m:i+2*m]);mass=x[i+2*m:i+3*m];d=x[i+3*m:i+4*m]
    assert len(x)==i+4*m and len(p)==n+1 and p[-1]==w
    assert l.bit_count()==4 and l&1
    assert all(I[j]==sum(bit(v,u[j])<<i for i,v in enumerate(a)) for j in range(m))
    cells=defaultdict(list)
    for j in range(m):
        assert mass[j]==0 or mass[j]==min(4,(2 if I[j].bit_count()==1 else 1)<<d[j])
        if mass[j]:
            cells[min(u[j]^v for v in range(8) if l>>v&1)].append(j)
    assert len(cells)==2 and sum(map(len,cells.values()))<=5
    clean=[v for v in cells.values() if len(v)<=2 and sum(mass[j] for j in v)==4]
    assert clean
    assert all(sorted(mass[j] for j in v) in ([4],[2,2]) for v in clean)
    return (a,u),l,tuple(u[v[0]] for v in clean)

def census():
    with tempfile.TemporaryDirectory(prefix="scc-two-cell-") as tmp:
        exe=Path(tmp)/"census"
        subprocess.run(["g++","-O3","-std=c++17","-Wall","-Wextra","-Werror",
            str(Path(__file__).with_name("rank_three_small_kernel_replay.cpp")),"-o",str(exe)],check=True)
        lines=subprocess.check_output([str(exe),"2","k2-envelopes"],text=True).splitlines()
    assert lines[-1]=="PASS" and "remaining envelopes 18912" in lines[-2]
    raw=[line for line in lines if line.startswith("ENV ")]
    assert len(raw)==len(set(raw))==18912
    E=Counter(map(parse,raw));keys={e[0] for e in E};F=defaultdict(list)
    for rest in combinations_with_replacement(range(16),7):
        a=(2,4,8)+rest
        r=sum(x>1 for x in a)
        if not 6<=r<=9:continue
        I=tuple(sum(bit(x,u)<<i for i,x in enumerate(a)) for u in range(8))
        if not all(I):continue
        low=tuple(u for u in range(8) if I[u].bit_count()<=2)
        if not low:continue
        support=0
        for u in low:support|=I[u]
        key=(tuple(sorted(a[i] for i in range(10) if support>>i&1)),low)
        if key in keys:F[key].append(I)
    assert len(keys)==108 and sum(map(len,F.values()))==1008
    hist=Counter();worst=Counter();clean_counts=Counter()
    for (key,l,cells),count in E.items():
        assert F[key]
        hs=[]
        for I in F[key]:
            h=min(sum(I[v].bit_count()==3 and (l>>(v^u)&1) for v in range(8)) for u in cells)
            hs.append(h);hist[h]+=count
        worst[max(hs)]+=count;clean_counts[len(cells)]+=count
    assert hist==Counter({0:68064,1:3744})
    assert worst==Counter({0:16752,1:2160})
    assert clean_counts==Counter({1:7488,2:11424})
    print("18912 envelopes; 108 keys; 1008 restored profiles; 71808 extensions")
    print("minimum weight-three count in saturated one/two-packet cells:",dict(sorted(hist.items())))
    print("worst over all restorations per envelope:",dict(sorted(worst.items())))

def target_block(x,y):
    s=y&1
    return ((x&y).bit_count()&1)^((1-s)*int(y>>1==0))^(s*int(x>>1==0))

def dual_check():
    W=[(-1)**(target_block(v&15,(v>>4)&15)^target_block((v>>8)&15,v>>12)) for v in range(65536)]
    h=1
    while h<len(W):
        for i in range(0,len(W),2*h):
            for j in range(i,i+h):
                a,b=W[j],W[j+h];W[j],W[j+h]=a+b,a-b
        h*=2
    assert set(map(abs,W))=={256}
    # Exact dual is the original target after swapping x and y in both blocks.
    assert all(int(w<0)==(target_block((v>>4)&15,v&15)^target_block(v>>12,(v>>8)&15)) for v,w in enumerate(W))
    print("65536 exact Walsh coefficients; dual equals target under blockwise x/y swap")

def amplitude_check():
    # Pointwise equality cases for saturated circular mass (mod 8).
    # Nonzero dyadic packets with nonzero residue have magnitude 2 or 4.
    c=lambda x:min(x%8,(-x)%8)
    rows=[(a,b) for a,b in product((0,2,-2,4,-4,8,-8,16,-16),repeat=2)
          if (a+b)%8==4 and c(a)+c(b)==4]
    assert all((abs(a)==abs(b)==2 and a==b) or
               (abs(a)==4 and b%8==0) or (abs(b)==4 and a%8==0) for a,b in rows)
    print("pointwise circular-mass equality cases verified:",len(rows))

if __name__=="__main__":
    census();dual_check();amplitude_check()
    print("RANK_THREE_K2_SATURATED_CELL_EXCLUSION PASS")
