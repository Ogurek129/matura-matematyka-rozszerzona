from audyt import *

pi, sq = math.pi, math.sqrt


@sprawdza("2014-maj#1")
def _():
    # zbior wartosci: probkujemy f na siatce i sprawdzamy, czy wartosci leza w (-inf,-2] u [2,inf)
    f = lambda x: (abs(x + 3) + abs(x - 3)) / x
    wart = [f(i / 1000) for i in range(-20000, 20001) if i != 0]
    assert all(v <= -2 + 1e-9 or v >= 2 - 1e-9 for v in wart)
    assert min(v for v in wart if v > 0) < 2 + 1e-2 and max(v for v in wart if v < 0) > -2 - 1e-2
    assert f(-3) == -2 and f(3) == 2 and f(-5) == -2 and f(5) == 2


@sprawdza("2014-maj#2")
def _():
    # warunek Delta i sumy kwadratow odleglosci, przez szukanie pierwiastkow numerycznie
    def sprawdz(m):
        b, c = -(2 * m + 2), 2 * m + 5
        d = b * b - 4 * c
        if d <= 0:
            return None
        x1, x2 = (-b - sq(d)) / 2, (-b + sq(d)) / 2
        return ((x1 + 1) ** 2 + (x2 + 1) ** 2) / 2

    wyniki = [m / 100 for m in range(-1000, 1001) if sprawdz(m / 100) is not None and abs(sprawdz(m / 100) - 6) < 0.02]
    assert all(m < -2 or m > 2 for m in wyniki)
    bliskie(sprawdz(-3), 6)
    assert sprawdz(1) is None  # m=1: Delta<0 w tym zakresie, wiec nie jest rozwiazaniem
    assert min(abs(m + 3) for m in wyniki) < 0.02


@sprawdza("2014-maj#3")
def _():
    g = lambda x: sq(3) * math.cos(x) - math.sin(x) - 1
    zerowe = zera(g, 0, 2 * pi)
    assert len(zerowe) == 2, zerowe
    assert any(abs(z - pi / 6) < 1e-4 for z in zerowe)
    assert any(abs(z - 3 * pi / 2) < 1e-4 for z in zerowe)


@sprawdza("2014-maj#4")
def _():
    for i in range(1, 2000):
        for j in range(1, 200):
            x, y = i / 100, j / 100
            assert (x + 1) * x / y + (y + 1) * y / x > 2


@sprawdza("2014-maj#5")
def _():
    # wspolrzedne niezaleznie z odleglosci srodkow i punktow styczności
    A, B, C = (0.0, 0.0), (3.0, 0.0), (0.0, 4.0)
    r = 1.0
    bliskie(math.dist(A, B), 3 * r)
    bliskie(math.dist(B, C), 5 * r)
    bliskie(math.dist(C, A), 4 * r)
    K = (A[0] + (B[0] - A[0]) / 3, 0.0)
    L = (B[0] + (C[0] - B[0]) * 2 / 5, B[1] + (C[1] - B[1]) * 2 / 5)
    M = (A[0] + (C[0] - A[0]) / 4, A[1] + (C[1] - A[1]) / 4)
    bliskie(math.dist(A, K), r)
    bliskie(math.dist(B, L), 2 * r)
    bliskie(math.dist(A, M), r)
    pole = lambda p, q, s: abs((q[0] - p[0]) * (s[1] - p[1]) - (s[0] - p[0]) * (q[1] - p[1])) / 2
    bliskie(pole(K, L, M) / pole(A, B, C), 1 / 5)


@sprawdza("2014-maj#6")
def _():
    a = pi / 7
    A, B, C = a, 2 * a, 4 * a
    bliskie(A + B + C, pi)
    assert C > pi / 2
    srodkowe = [2 * (pi - C), 2 * B, 2 * A]  # ASB, ASC, BSC
    bliskie(srodkowe[1] - srodkowe[0], srodkowe[2] - srodkowe[1])
    bliskie(math.degrees(srodkowe[0]), 1080 / 7)
    bliskie(math.degrees(srodkowe[1]), 720 / 7)
    bliskie(math.degrees(srodkowe[2]), 360 / 7)


@sprawdza("2014-maj#7")
def _():
    # q=1/100, log a1 = 100 -> a1=10^100; sprawdzamy sume logow numerycznie dla malego zbioru
    q = 1 / 100
    a1 = 10.0 ** 100
    a = [a1 * q ** (n - 1) for n in range(1, 101)]
    odd = sum(a[0::2])
    even = sum(a[1::2])
    bliskie(odd / even, 100, 1e-6)
    bliskie(sum(math.log10(x) for x in a), 100, 1e-6)


@sprawdza("2014-maj#8")
def _():
    O = (4.0, 2 * sq(3))
    R = 4.0
    A, B, C = (0, 2 * sq(3)), (2, 0), (6, 0)
    for P in (A, B, C):
        bliskie(math.dist(O, P), R)
    E = (6, 4 * sq(3))
    bliskie(math.dist(O, E), R)
    n = (E[0] - O[0], E[1] - O[1])
    # styczna: n.(X-E)=0 -> x + sqrt3 y - 18 = 0
    bliskie(1 * 6 + sq(3) * 4 * sq(3) - 18, 0)
    d = abs(O[0] + sq(3) * O[1] - 18) / sq(1 + 3)
    bliskie(d, R)


@sprawdza("2014-maj#9")
def _():
    a, b, c = 48.0, 40.0, 40.0
    s = (a + b + c) / 2
    P = sq(s * (s - a) * (s - b) * (s - c))
    bliskie(P, 768)
    R = a * b * c / (4 * P)
    bliskie(R, 25)
    h = sq(65 ** 2 - R ** 2)
    bliskie(h, 60)
    bliskie(P * h / 3, 15360)


@sprawdza("2014-maj#10")
def _():
    # brute force po calkowitych m: trzy rozne pierwiastki rzeczywiste, jeden jest srednia dwoch pozostalych
    def pierwiastki(m):
        p = [1, 2, 2, 1]
        # czynnik sześcienny: (x+1)(x^2+x+1), tylko -1 jest rzeczywisty
        zb = {-1.0}
        d = (2 * m + 1) ** 2 - 4 * (m * m + m)
        if d < 0:
            return None
        zb |= {((2 * m + 1) - sq(d)) / 2, ((2 * m + 1) + sq(d)) / 2}
        return zb if len(zb) == 3 else None

    wynik = []
    for m in range(-50, 51):
        z = pierwiastki(m)
        if z is None:
            continue
        if any(abs(a - (b + c) / 2) < 1e-9 for a in z for b in z for c in z if len({a, b, c}) == 3):
            wynik.append(m)
    assert wynik == [-3, 0], wynik


@sprawdza("2014-maj#11")
def _():
    import itertools as it
    wszystkie = list(it.combinations(range(1, 11), 3))
    bliskie(len(wszystkie), 120)
    sprzyj = sum(1 for t in wszystkie if any(t[i] == sum(t) - t[i] for i in range(3)))
    assert sprzyj == 20, sprzyj
    bliskie(sprzyj / len(wszystkie), 1 / 6)
