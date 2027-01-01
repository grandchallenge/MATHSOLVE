"""WP03. Python 3.12 + mpmath 1.3.0. Use assertions. No random sampling."""
import mpmath as mp
from math import factorial
from collections import Counter

mp.mp.dps = 70


def close(x,y):
    return mp.almosteq(x,y,rel_eps=mp.mpf('1e-60'),abs_eps=0)


def partitions(n, least=3):
    if n == 0:
        yield ()
    for j in range(least, n+1):
        for rest in partitions(n-j, j):
            yield (j,)+rest


def probability(n, f, check=False):
    # Z[k] = total labeled weight / k!, at the SAME regulator for all k.
    Z = [mp.mpf(1), 0, 0]
    for k in range(3, n+1):
        Z.append(mp.fdot(f[3:k+1], Z[k-3::-1])/(2*k))
    if check:
        direct = mp.fsum(mp.fprod(f[j]/(2*j) for j in p) /
                         mp.fprod(factorial(a) for a in Counter(p).values())
                         for p in partitions(n))
        assert close(Z[n], direct)
    return f[n]/(2*n*Z[n])


def weights(n, h, sign):
    return [0]*3 + [(-mp.expm1(-k*h))**sign for k in range(3,n+1)]


def control(n):
    return [0]*3+[mp.mpf(1)/k for k in range(3,n+1)]


def test():
    for n in range(6, 21):
        u = probability(n, [mp.mpf(1)]*(n+1), True)
        if n == 6:
            assert close(u, mp.mpf(6)/7)
        probability(n, control(n), True)
        for h in (mp.mpf('1e-7'), 1/mp.mpf(n), mp.log(2)):
            mu = 2*mp.sinh(h/2)
            g = weights(n,h,-1)
            for k in range(3,n+1):
                eig = [mu**2 + 4*mp.sin(mp.pi*j/k)**2 for j in range(k)]
                assert close(mp.sqrt(mp.fprod(eig))*g[k]*mp.exp(-k*h/2),1)
                assert close(mp.fprod(4*mp.sin(mp.pi*j/k)**2
                                             for j in range(1,k)), k*k)
            inv = weights(n,h,1)
            assert probability(n,g,True) <= u <= probability(n,inv,True)
        for spectrum in ([1,mp.mpf('.97')],[1,1],[1,mp.mpf('.3'),mp.mpf('.1')]):
            f = [mp.fsum(x**k for x in spectrum) for k in range(n+1)]
            assert probability(n,f,True) <= u
    print('PASS: partitions, Fourier determinants and transfer bounds, n=6..20')


test()
print('n uniform G(h=ln2) G(1/n) G(1/n^2) reciprocal(1/n) reciprocal(1/n^2) deleted')
for n in (6,12,30,100,300,1000):
    t = mp.mpf(1)/n
    row = [probability(n, [mp.mpf(1)]*(n+1))]
    for s,h in [(-1,mp.log(2)),(-1,t),(-1,t*t),(1,t),(1,t*t)]:
        row.append(probability(n,weights(n,h,s)))
    row.append(probability(n,control(n)))
    print(n,*(mp.nstr(x,9) for x in row))
print('deleted limit',mp.nstr(mp.exp(-(mp.pi**2/6-mp.mpf(5)/4)/2),12))
