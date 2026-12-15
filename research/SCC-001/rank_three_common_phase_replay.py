# Exact standard-library replay; g++ C++17 required for pinned predecessor census.
from pathlib import Path
import subprocess
import tempfile
from collections import Counter,defaultdict
from itertools import combinations_with_replacement

def bit(a,u):return ((u&(a>>1)).bit_count()&1)^(a&1)

def parse(line):
 a=list(map(int,line.split()[1:]));n,m,b,w=a[:4];A=tuple(a[4:4+n]);p=a[4+n:5+2*n];i=5+2*n;I=a[i:i+m];u=tuple(a[i+m:i+2*m]);mass=a[i+2*m:i+3*m];d=a[i+3*m:i+4*m];j=next(j for j in range(m) if mass[j] and I[j].bit_count()==1 and d[j]==2);v=I[j].bit_length()-1
 assert sum(x>1 for x in p[:-1])==1 and p[v].bit_count()==4 and w.bit_count()==2
 assert all(d[k]==0 for k in range(m) if mass[k] and k!=j)
 assert len([k for k in range(m) if mass[k] and k!=j])<=3
 assert len([k for k in range(m) if mass[k] and k!=j and I[k].bit_count()==1])<=2
 assert sum(1 for k in range(m) if mass[k] and I[k].bit_count()==1 and d[k]==2)==1
 assert p[-1]==w and (p[v]&w)==1 and all(x==1 for k,x in enumerate(p[:-1]) if k!=v)
 assert all(I[k]==sum(bit(x,u[k])<<i for i,x in enumerate(A)) for k in range(m))
 f=next(f for f in range(1,8) if all(not((f&x).bit_count()%2) for x in range(8) if p[v]>>x&1))
 assert all((f&(u[k]^u[j])).bit_count()%2 for k in range(m) if k!=j and mass[k] and I[k].bit_count()==1)
 return (A,u), b,w,p[v],u[j],f

# Recover the exact prior relaxed envelopes, without trusting a saved count or fixture.
with tempfile.TemporaryDirectory(prefix="scc-common-phase-") as tmp:
 exe=Path(tmp)/"census"
 subprocess.run(["g++","-O3","-std=c++17","-Wall","-Wextra","-Werror",str(Path(__file__).with_name("rank_three_small_kernel_replay.cpp")),"-o",str(exe)],check=True)
 lines=subprocess.check_output([str(exe),"1","overlap-envelopes"],text=True).splitlines()
assert lines[-1]=="PASS" and any("overlap exclusions 10728 remaining 3936" in l for l in lines)
E=Counter(parse(l) for l in lines if l.startswith("ENV "))
assert sum(E.values())==len(E)==3936
keys={x[0] for x in E};F=defaultdict(list)
for rest in combinations_with_replacement(range(16),7):
 a=(2,4,8)+rest
 r=sum(x>1 for x in a)
 if r<6 or r==10:continue
 I=tuple(sum(bit(x,u)<<i for i,x in enumerate(a)) for u in range(8))
 if not all(I):continue
 low=tuple(u for u in range(8) if I[u].bit_count()<=2)
 if not low:continue
 support=0
 for u in low:support|=I[u]
 A=tuple(sorted(a[i] for i in range(10) if support>>i&1))
 key=(A,low)
 if key in keys:F[key].append((a,I,support))
assert len(keys)==406 and sum(map(len,F.values()))==10166
assert sum(len(F[k[0]])*v for k,v in E.items())==157856
print('unique envelopes',len(E),'keys',len(keys),'full profiles',sum(map(len,F.values())),'expanded',sum(len(F[k[0]])*v for k,v in E.items()),flush=True)

def span_rank(vectors):
 basis={}
 for v in vectors:
  while v:
   k=v.bit_length()-1
   if k in basis:v^=basis[k]
   else:basis[k]=v;break
 return len(basis)
def eligible(a,I,support,b,w,P,jlabel,f):
 j=I[jlabel].bit_length()-1
 lam=w.bit_length()-1
 # all candidate receivers have no self-dependency; remove any that would form a cycle with j.
 # j receives plane P, so each source row nonzero on P must be before j.
 depP=sum(1<<i for i,x in enumerate(a) if any(((x>>1)&v).bit_count()%2 for v in range(1,8) if P>>v&1))
 if depP>>j&1:return None
 depL=sum(1<<i for i,x in enumerate(a) if ((x>>1)&lam).bit_count()%2)
 allowed=((1<<10)-1)&~(support|depL)
 if depL>>j&1:allowed&=~depP
 if allowed.bit_count()<2:return None
 return j,lam,allowed

def rank_test(a,I,support,b,w,P,jlabel,f):
 e=eligible(a,I,support,b,w,P,jlabel,f)
 if e is None:return -1,0
 j,lam,allowed=e
 # overestimate all normal spaces by full coordinate span. Include all potentially contributing flags.
 union=0
 for u,mask in enumerate(I):
  wt=mask.bit_count()
  if wt==2 and not ((f&(u^jlabel)).bit_count()%2):union|=mask
  elif wt==3 and mask&allowed:union|=mask
 return 2*(union&~(1<<j)).bit_count(),allowed
C=Counter();besthist=Counter();weak=Counter();weakbest=Counter();surv=0
for env,count in E.items():
 key,b,w,P,jlabel,f=env
 best=-1;weakmax=-1
 for a,I,support in F[key]:
  r,allowed=rank_test(a,I,support,b,w,P,jlabel,f);C[r]+=count;best=max(best,r)
  j=I[jlabel].bit_length()-1;union=0
  for u,mask in enumerate(I):
   wt=mask.bit_count()
   if wt==2 and not ((f&(u^jlabel)).bit_count()%2):union|=mask
   elif wt==3 and mask&~support:union|=mask
  wr=2*(union&~(1<<j)).bit_count();weak[wr]+=count;weakmax=max(weakmax,wr)
 besthist[best]+=count;weakbest[weakmax]+=count
 if best>=14:surv+=count
print('relaxed full profile rank hist',C,'best per envelope',besthist,'surviving envelopes',surv,flush=True)
print('no chronology comparison',weak,'best per envelope',weakbest,flush=True)

assert C==Counter({0:84784,-1:48232,4:22032,8:1440,6:1368})
assert besthist==Counter({0:3880,8:56}) and surv==0
assert weakbest==Counter({6:1656,12:728,10:648,0:392,8:240,4:192,16:56,14:24})

# Independent literal target evaluation, integer Walsh transform and ANF of its sign.
def block(v):
 x=v&15;y=v>>4;s=y&1
 return ((x&y).bit_count()&1)^((1-s)*int((y>>1)==0))^(s*int((x>>1)==0))

def fwht(A):
 A=A[:];h=1
 while h<len(A):
  for i in range(0,len(A),2*h):
   for j in range(i,i+h):a,b=A[j],A[j+h];A[j],A[j+h]=a+b,a-b
  h*=2
 return A
W=fwht([(-1)**(block(v&255)^block(v>>8)) for v in range(65536)])
assert set(map(abs,W))=={256}
g=[int(x<0) for x in W]
# The dual's switch is on the first x-frequency coordinate. Verify the exact formula.
def dual_block(v):
 a=v&15;b=v>>4;s=a&1
 return ((a&b).bit_count()&1)^((1-s)*int((a>>1)==0))^(s*int((b>>1)==0))
assert all(g[v]==(dual_block(v&255)^dual_block(v>>8)) for v in range(65536))
A=g[:]
for i in range(16):
 for v in range(65536):
  if v>>i&1:A[v]^=A[v^(1<<i)]
H=[v for v,c in enumerate(A) if c and v.bit_count()==4]
assert max(v.bit_count() for v,c in enumerate(A) if c)==4
assert len(H)==4
# Contractions in the cubic monomial basis, represented by exact integer bitsets.
mon=sorted({v^(1<<i) for v in H for i in range(16) if v>>i&1});idx={v:i for i,v in enumerate(mon)}
rank=span_rank([sum(1<<idx[v^(1<<i)] for v in H if v>>i&1) for i in range(16)])
assert rank==14
print('literal target: 65536 Walsh signs, all magnitudes 256; dual formula exact; degree 4; contraction rank',rank)
print('RANK_THREE_K1_COMMON_PHASE_EXCLUSION PASS')
