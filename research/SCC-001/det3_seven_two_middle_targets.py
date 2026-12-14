#!/usr/bin/env python3
"""Convert the complete protected two-middle local envelope to joint polar targets.
Affine supports are translated back to their direction spaces before polar comparison.
"""
from det3_seven_one_middle_targets import sig
from det3_seven_rank4_exceptional_replay import span, par
import json,sys

def qm(n): return [m for m in range(1<<n) if m.bit_count()<=2]
def translate_sign(B,c):
    S=Q=0
    for i,x in enumerate(span(B)):
        S |= 1<<x
        v=0
        for j,m in enumerate(qm(len(B))):
            if i&m==m: v^=(c>>j)&1
        Q |= v<<x
    return S,Q

def main():
    data=json.load(sys.stdin)
    assert data['status']=='PASS'
    assert len(data['two_middle_fits'])==53
    assert sum(len(f['sign_assignments']) for f in data['two_middle_fits'])==57
    out=set(); forms=set(); offsets=0
    for f in data['two_middle_fits']:
        a={8:5,16:6}[f['high_magnitude']]
        H=f['high_support_mask']
        assert H&1
        offsets+=bool(f['second_offset'])
        for q in f['sign_assignments']:
            F,u=translate_sign(f['first_direction_basis'],q['first_coefficients'])
            G,v=translate_sign(f['second_direction_basis'],q['second_coefficients'])
            # Coefficients are in the direction basis, for the affine coset parametrized
            # by second_offset+sum z_i B_i. No support point is dropped.
            S=[F,G,H]; Q=[q['low_negative_truth_mask'],u,v,0]
            for s,p in [(S,Q),([G,F,H],[Q[0],v,u,0])]:
                out.add(tuple(sig(s,p))+(a,))
                forms.add(tuple(s+p)+(a,))
    assert offsets==43
    print(len(out),54)
    for s in sorted(out):print(*s)
    print(len(forms))
    for f in sorted(forms):print(*f)
    print("target signatures",len(out),"forms",len(forms), "offset configurations",offsets,file=sys.stderr)
if __name__=='__main__':main()
