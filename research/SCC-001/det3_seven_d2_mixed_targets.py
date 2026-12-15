#!/usr/bin/env python3
"""Rank histogram of the restricted determinant mixed trilinear form."""
from det3_seven_rank4_exceptional_replay import annihilator,span,rank,contract,par
from itertools import combinations
import subprocess,sys
def signature(B):
    S=[0]*49
    for a in span(B)[1:]:
        T=[contract(a,b) for b in B]
        f=rank(T)
        w=rank(sum(par(x&c)<<j for j,c in enumerate(B)) for x in T)
        assert f>=1
        S[7*w+f]+=1
    assert sum(S)==63
    return tuple(S)
def main(exe):
    O=[tuple(map(int,l.split())) for l in subprocess.check_output([exe],text=True).splitlines()]
    assert len(O)==68 and sum(s[-1] for s in O)==788035
    T={signature(annihilator(p)) for *p,n in O}
    print(len(T))
    for s in sorted(T):print(*s)
if __name__=='__main__':main(sys.argv[1])
