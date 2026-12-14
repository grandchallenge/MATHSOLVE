from det3_seven_one_middle_local_replay import *
def pol(f,x,y):return ((f>>x)^(f>>y)^(f>>(x^y))^f)&1
def pr(S,fs):
 B=basis(bits(S));return len(basis(sum((sum(pol(f,x,y) for f in fs)%2)<<i for i,y in enumerate(B)) for x in B))
def sig(S,Q):
 out=[pr(ALL,[Q[0]])]
 for m in range(1,8):
  T=ALL;J=[0]
  for i in range(3):
   if m>>i&1:T&=S[i];J.append(i+1)
  out.append(T.bit_count().bit_length()-1)
  for k in range(1,1<<len(J)):out.append(pr(T,[Q[j] for i,j in enumerate(J) if k>>i&1]))
 return out
def main():
 out=set();forms=set()
 for f in json.load(sys.stdin)['examples']:
  S=[f[k] for k in ['F','G','H']];Q=[f[k] for k in ['low_negative','middle_negative','first_high_negative','second_high_negative']]
  for s,q in [(S,Q),([S[0],S[2],S[1]],[Q[0],Q[1],Q[3],Q[2]])]:
   out.add(tuple(sig(s,q)));forms.add(tuple(s+q))
 assert len(out)==6 and all(len(s)==53 for s in out) and len(forms)==12
 print(len(out),len(next(iter(out))))
 for s in sorted(out):print(*s)
 print(len(forms))
 for f in sorted(forms):print(*f)
if __name__=='__main__':main()
