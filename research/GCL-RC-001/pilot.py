"""GCL-RC-001 WP01 and WP02. Python 3 with mpmath. Run with assertions."""
import mpmath as mp
from math import comb, factorial
from itertools import count

mp.mp.dps = 100


def walks(n, steps):
    return sum(comb(steps, j) for j in range(steps+1) if (2*j-steps)%n == 0)


def heat(n,t):
    return mp.fsum(mp.exp(-4*t*mp.sin(mp.pi*j/n)**2) for j in range(n))/n


def poisson(n,t):
    # Directly update the probability distribution conditional on step count.
    v = [mp.mpf(1)]+[mp.mpf(0)]*(n-1)
    w = mp.exp(-2*t)
    total = mp.mpf(0)
    for k in count():
        total += w*v[0]
        w *= mp.mpf(2*t)/(k+1)
        if k+1 > 4*t and 2*w < mp.mpf('1e-83'):
            return total
        v = [(v[i-1]+v[(i+1)%n])/2 for i in range(n)]


for m in (5,8,16,32):
    assert all(walks(m,k)==walks(2*m,k) for k in range(m))
    assert walks(m,m)-walks(2*m,m)==2
    row = []
    for t in (1,m*m):
        delta = heat(m,t)-heat(2*m,t)
        assert abs(delta-poisson(m,t)+poisson(2*m,t)) < mp.mpf('1e-80')
        assert 0 < delta <= min(mp.mpf(2)**m/factorial(m),1) if t==1 else delta>0
        row.append(mp.nstr(delta,9))
    print(m,*row)

# Unit edge stiffness and squared mass 1/2 give r = 1/2.
for k in range(3,101):
    det = mp.fprod(mp.mpf('0.5')+4*mp.sin(mp.pi*j/k)**2 for j in range(k))
    assert abs(det/2**k-(1-mp.mpf(2)**(-k))**2)<mp.mpf('1e-88')
def partitions(n,lo=3):
    if n==0:
        yield ()
    for k in range(lo,n+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


for s in (-1,0,1):
    def f(k):
        return (1-mp.mpf(2)**(-k))**s
    Z = [mp.mpf(1),0,0]
    for n in range(3,101):
        Z.append(mp.fsum(f(k)*Z[n-k]/(2*n) for k in range(3,n+1)))
        if n <= 20:
            separate = mp.fsum(mp.fprod(f(k)/(2*k) for k in p) /
                        mp.fprod(factorial(p.count(k)) for k in set(p))
                        for p in partitions(n))
            assert mp.almosteq(Z[n], separate)
        if s == 0 and n == 6:
            assert mp.almosteq(Z[n]*factorial(n),70)
        for k in range(3,n-2):
            assert mp.sign(f(n)-f(k)*f(n-k))==s
        if n in (6,12,30,100):
            print(s,n,mp.nstr(100*f(n)/(2*n*Z[n]),8))
