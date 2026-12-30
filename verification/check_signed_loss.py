"""Check tagged loss counts, Fourier inversion and the coherent bound (Python 3)."""
from math import comb, cos, exp, isqrt, pi, sqrt


def check(n):
    m = isqrt(n)
    a = [max(0, 1 - ((k - n/2) / n**0.75)**2)**3 for k in range(n+1)]
    norm = sqrt(sum(x*x for x in a))
    a = [x/norm for x in a]
    y = [[sqrt(comb(k, j) / 2**k) for j in range(k+1)] for k in range(n+1)]

    def dot(k, l):
        return sum(x*z for x, z in zip(y[k], y[l]))

    b = [sum(a[k]*a[k+h]*dot(k, k+h)*dot(n-k, n-k-h)
             for k in range(n+1-h)) for h in range(m+1)]
    w = [sum(cos(pi*j*l/m) / b[min(j, 2*m-j)]
             for j in range(2*m)) / (2*m) for l in range(2*m)]
    for h in range(m+1):
        assert b[h] <= exp(-h*h/(2*n)) + 1e-11
        assert abs(b[h]*sum(z*cos(pi*h*l/m) for l, z in enumerate(w))-1) < 1e-11
        if n <= 8:
            direct = 0
            for mask in range(1 << n):
                loss = mask.bit_count()
                for u in range(loss+1):
                    def amplitude(k):
                        r = k-u
                        if r < 0 or r > n-loss:
                            return 0
                        return a[k]*sqrt(comb(loss, u)*comb(n-loss, r)/comb(n, k))
                    direct += sum(amplitude(k)*amplitude(k+h)
                                  for k in range(n+1-h))/2**n
            assert abs(direct-b[h]) < 1e-11
    assert abs(sum(map(abs, w))*b[m]-1) < 1e-11
    print(n, m, round(b[m], 8), round(1/b[m], 8))


if __name__ == '__main__':
    for n in [1, 2, 4, 8, 16, 64, 256, 576]:
        check(n)
