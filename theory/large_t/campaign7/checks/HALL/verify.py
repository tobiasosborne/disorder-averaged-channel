"""Small rational inequalities for Campaign 7 HALL. No disorder sampling."""
from fractions import Fraction


def clean(j):
    return (j + 1) * (2 if j % 3 == 2 else 1)


def cone_checks():
    moments = []
    for j in range(93):
        convolution = sum(clean(j - 1 - k) * moments[k] for k in range(j))
        moments.append(clean(j) + Fraction(convolution, 25))
    for n in range(4, 24):
        cost = sum(moments[:4*n+1]) + sum(moments[:4*n-1])
        threshold = (1024*n)**2 * (4*n - 2)
        assert 100 * cost < (9 if n <= 20 else 84) * threshold


def certificate_checks():
    from math import comb, factorial
    f = Fraction
    d = f('2.733')
    g_min, g_max = f('1.366025'), f('1.366026')
    assert (2*g_min-1)**2 < 3 < (2*g_max-1)**2
    assert 6*g_min-g_max**3 > f('5.647')
    assert 6-3*g_min**2 < f('.403') and 2-g_min**2 < f('.14')
    assert 2-g_max > f('.63397') and f('.182')*(f('.575')/(2-g_min))**2 > f('.149')
    assert 2*d*f('.182') < 1 and f('4.733')*f('3.466')*f('.059') < 1
    assert f('.0161')*sum((f(23,8)**2/2)**j / factorial(j) for j in range(17)) > 1
    assert (f('.4')*f('2.49')*f('.0161'))**3 * f(8,575) < f('.00386')**3
    assert f('.00386')*f('.02614') < f('.000101')
    assert f('.02614')**9 < f('.2')**20
    assert f('.45')*f('.149')/f('1.15') < f('.059')
    k = f('.094')
    assert f('.025')-d*k*k/(2*(1-k*k)) > f('.0125')
    assert 80**2*(1+2/f('.0925'))**4 < 1200**3
    assert 1200*f('.00386')*f('.2') < f('.927')
    assert 1200 < 20000*(1-f('.927'))
    p = f('5.647')
    r = 16/p**2

    def integral(j):
        partial = sum(comb(2*i+j-1,j-1)*comb(2*i,i)**2/p**(2*i) for i in range(21))
        tail = r**21*((1+42*(j-1))/(1-r)+2*(j-1)*r/(1-r)**2)
        return (partial+tail)/p**j
    assert integral(2) < f('.27')**2
    assert (6*f('1.367')*integral(1)+f('.403')**2*integral(2))/3 < f('.76')**2
    assert f('.12')*f('.76')**2+f('.927')*f('.05')**2 < f('.268')**2
    assert (f('.268')+f('.017')*f('.76'))**2+(f('.04')*f('.76'))**2 < f('.283')**2
    k = f('.010')
    cost = d*(k+k*k/(2*(1-k)))
    assert f('.63397')-f('.575')-f('.017')-cost > f('.01448')
    assert f('.76')+(f('.283')+f('.76')*cost)/f('.01448') < f('21.8')
    assert f('21.8')**2*(1+2/f('.0097'))**4 < 9600**3
    assert 9600 < 320000*(1-9600*f('.000101'))
    k = f('.0075')
    assert d*k/(1-k) < f('.021')
    assert (1/f('.019'))**2*(1+2/f('.0072'))**4 < 320000**3


def cut_checks():
    # Endpoint bounds at the smallest allowed fourth root.
    a = 10**4
    m = a**4
    assert 2*a*(6*m**5+1) < m**6
    assert 2*m*(a**14+1)*2 < m**5
    assert 2*a**25 + 2*(1+a**26) + 1 + 2*a < m**7
    # e^(-a) <= m^(-51) since 51*log(m)<51*16*3<a.
    assert 51*16*3 < a
    assert 4*a*m**6*(m**7 + 2) < m**15
    assert 10+28*16*3 < a
    assert 1+30*16*4 < a//2
    assert 24 < a
    assert 4**2*8*(100*a**5+1) < m**8
    assert (Fraction(100,m) + Fraction(9*10**70,m**10)
            + Fraction(360*201**2,a**10)) < Fraction(1,10**12)
    assert 162*5*10 + 1 < 10**4
    assert 162*10**3+1 < 2*10**5


def annulus_checks():
    B = 1024
    N = 4*B
    assert 260*3616 < 10**6
    assert 4000*5**16*B <= N**7
    assert 6*10**6 < 3**16 and 36*10**9 < N**3
    assert 2**56 <= 2**80 // 2**24
    assert (8000*5**16)**2 < N**10*(1-Fraction(1,B**16))
    assert 256*4*81 < 10**5*(1-Fraction(1,B**6))


if __name__ == "__main__":
    cone_checks()
    certificate_checks()
    cut_checks()
    annulus_checks()
