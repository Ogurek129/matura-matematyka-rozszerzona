from audyt import *
from a2019 import kat
from a2023 import il, minus, pole_wielokata
from a2024 import siatka

pi, sq, s, c = math.pi, math.sqrt, math.sin, math.cos
comb = math.comb
P = "probna-nowa-era-2015#"
Q = "probna-nowa-era-2016#"


@sprawdza(P + "1")
def _():
    bliskie(pochodna(lambda x: (2 * x * x - x) / (x + 1), 1), 1.25, 1e-5)


@sprawdza(P + "2")
def _():
    f = lambda x: (x**3 - 8) / (x * x - x - 2)
    bliskie(f(2.000001), 4, 1e-4)


@sprawdza(P + "3")
def _():
    bliskie((16 ** (1 / 3)) ** (3 / (4 * math.log(2, 5))), 5)


@sprawdza(P + "4")
def _():
    bliskie(s(2 * (pi - math.atan(2))), -0.8)


@sprawdza(P + "5")
def _():
    _x, v = minimum(lambda x: math.hypot(x + 2, (x + 7) / 2), -10, 10)
    bliskie(v * v, 5)


@sprawdza(P + "6")
def _():
    a = 10 / 7
    bliskie(-a * a + (8 + a * a) - 7 * a + 6, 4)


@sprawdza(P + "7")
def _():
    n = 10**5
    bliskie(sum(3 * k - 1 for k in range(1, n + 1)) / (2 * n - 3) ** 2, 0.375, 1e-4)


@sprawdza(P + "8")
def _():
    q = 1 / 6
    bliskie(sum(q**k for k in range(60)), 7 * sum(q**k for k in range(1, 60, 2)))


@sprawdza(P + "9")
def _():
    assert sum(x[-1] in "246" and x.count("5") == 3 for x in map("".join, itertools.product("123456", repeat=6))) == 750


@sprawdza(P + "10")
def _():
    w = [2 + s(2 * x / 1000 + pi / 6) + c(2 * x / 1000) for x in range(7000)]
    bliskie(min(w), 2 - sq(3), 1e-4)
    bliskie(max(w), 2 + sq(3), 1e-4)


@sprawdza(P + "11")
def _():
    for x in range(-500, 500):
        y = sq(2) * x * x - 8 * sq(2) * x + 16 * sq(2) - 2
        assert (abs(y - round(y)) < 1e-7) == (x == 4), x


@sprawdza(P + "12")
def _():
    a, b = 3.0, 5.0
    A, B = (-a / 2, 0), (a / 2, 0)
    C = (0, sq(b * b - a * a / 4))
    bliskie(math.dist(A, ((B[0] + C[0]) / 2, C[1] / 2)), sq(2 * a * a + b * b) / 2)


@sprawdza(P + "13")
def _():
    f = lambda x: abs(math.log(x + 4, 0.5))

    def dwa_ujemne(m):
        return len([x for x in zera(lambda x: f(x) - m, -3.9999999, 10) if x < -1e-6]) == 2

    siatka(dwa_ujemne, lambda m: 0 < m < 2, -1, 4, [0, 2], 100)


@sprawdza(P + "14")
def _():
    f = lambda x: x**3 - 3 * x * x + x
    bliskie(pochodna(f, 1), -2, 1e-5)
    bliskie(f(1), -2 * 1 + 1)


@sprawdza(P + "15")
def _():
    w = [p for p in itertools.permutations(range(1, 10), 3) if p[0] * p[1] == 8]
    bliskie(sum(sum(p) % 3 == 0 for p in w) / len(w), 3 / 7)


@sprawdza(P + "16")
def _():
    siatka(
        lambda k: (k - 3) ** 2 + ((k - 2) ** 2 - 2) ** 2 <= 5 + 1e-9,
        lambda k: abs(k - 1) < 1e-9 or 2 <= k <= 4,
        -2, 6, [2, 4], 1600,
    )


@sprawdza(P + "17")
def _():
    a = 1.0
    A, E, G, F = (0, 0, 0), (a / 2, 0, a / 2), (a / 3, a / 3, 2 * a / 3), (0, a / 2, a / 2)
    for X in (E, F, G):
        bliskie(il(X, (-1, -1, 1)), 0)
    pole = 0
    for X, Y in ((E, G), (G, F)):
        cr = (X[1] * Y[2] - X[2] * Y[1], X[2] * Y[0] - X[0] * Y[2], X[0] * Y[1] - X[1] * Y[0])
        pole += math.hypot(*cr) / 2
    bliskie(pole, sq(3) / 6)


@sprawdza(P + "18")
def _():
    y, v = minimum(lambda y: -(y - 4) * sq(48 - y * y), 4, 4 * sq(3))
    bliskie(y, 6, 1e-5)
    bliskie(math.hypot(sq(48 - 36), 2), 4)


@sprawdza(Q + "1")
def _():
    assert sum(x for x in range(-50, 51) if abs(abs(x - 4) - 2) == 3) == 8


@sprawdza(Q + "2")
def _():
    a = [4.0]
    for _i in range(12):
        a.append(2 * a[-1] / sq(2))
    for n in range(1, 10):
        bliskie(a[n - 1] + a[n + 1], 3 * 2 ** ((n + 3) / 2))


@sprawdza(Q + "3")
def _():
    takie_same(zera(lambda x: 2 * x**3 - 9 * x * x - 4 * x - 5, -20, 20), [5])


@sprawdza(Q + "4")
def _():
    x = 3.0
    y = x ** (2 / 3)
    z = y ** (3 / 4)
    bliskie(math.log(x**0.25, z), 0.5)


@sprawdza(Q + "5")
def _():
    assert len(list(itertools.product(range(6), repeat=4))) == 1296


@sprawdza(Q + "6")
def _():
    k, n = 9 / 4, 10**7
    # licznik i mianownik podzielone przez n!
    bliskie((k - 1 / (n * (n - 1))) / (k - 2 + k / n), 9, 1e-4)


@sprawdza(Q + "7")
def _():
    bliskie(sum((-1) ** n * 117 * (4 / 9) ** n for n in range(100)), 81)


@sprawdza(Q + "8")
def _():
    for al in (0.1, 0.25, 0.4):
        C, A = (0, 0), (0, 5)
        D, B = (5 * math.tan(al), 0), (5 * math.tan(3 * al), 0)
        a = B[0] - D[0]
        bliskie(math.dist(A, D), a * (1 - 4 * s(al) ** 2) / (2 * s(al)))


@sprawdza(Q + "9")
def _():
    _x, v = minimum(lambda x: 3 * x**10 - 5 * x**6 + 3, 0, 2)
    bliskie(v, 1)


@sprawdza(Q + "10")
def _():
    pkt = [k * pi for k in range(3)] + [pi / 4 + k * pi / 2 for k in range(4)]
    f = lambda x: s(x) * c(3 * x) + math.tan(x) * c(x) ** 2
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    for i in range(100000):
        x = i / 100000 * 2 * pi
        assert abs(c(x)) < 1e-3 or abs(f(x)) > 1e-6 or min(abs(x - p) for p in pkt) < 1e-3, x


@sprawdza(Q + "11")
def _():
    f = lambda x: (x + 3) / (1 - x)
    for x, b in ((-1, 2), (3, -6)):
        bliskie(pochodna(f, x), 1, 1e-5)
        bliskie(f(x), x + b)


@sprawdza(Q + "12")
def _():
    def p(n):
        par = list(itertools.combinations(range(n), 2))
        return sum(b - a >= 3 for a, b in par) / len(par)

    takie_same([n for n in range(2, 150) if abs(p(n) - 7 / 12) < 1e-12], [9])


@sprawdza(Q + "13")
def _():
    r = 2 * sq(5)
    A, B, C, D = (-4 * sq(5), 0), (4 * sq(5), 0), (sq(5), 2 * r), (-sq(5), 2 * r)
    bliskie(math.dist(A, (0, r)), 10)
    bliskie((B[0] - C[0]) / math.dist(B, C), 0.6)
    bliskie(math.dist(B, C) * 2, 10 * sq(5))  # warunek opisania na okręgu
    bliskie(pole_wielokata([A, B, C, D]), 100)


@sprawdza(Q + "14")
def _():
    O, k = (0, 3), -2
    A1, B1 = ((2 * k, 3 + 3 * k), (-4 * k, 3 + 1 * k))
    bliskie(A1[0] + 2 * A1[1] + 10, 0)
    for X in (A1, B1):
        bliskie((X[0] - 2) ** 2 + (X[1] + 1) ** 2, 40)


@sprawdza(Q + "15")
def _():
    def war(a):
        d = 36 * (a - 1) ** 2 - 32
        if d <= 0:
            return False
        x1, x2 = (6 * (a - 1) - sq(d)) / 2, (6 * (a - 1) + sq(d)) / 2
        return x1**3 + x2**3 <= 9 * x1 * x2 + 1e-9

    g = 2 * sq(2) / 3
    siatka(war, lambda a: a < 1 - g or 1 + g < a <= 2, -5, 5, [1 - g, 1 + g, 2], 2000)


@sprawdza(Q + "16")
def _():
    h, _v = minimum(lambda h: -((16 - h) ** 2) * h, 0, 16)
    bliskie(h, 16 / 3, 1e-5)


R = "probna-nowa-era-2017#"


def przec(P1, u, P2, v):
    w = minus(P2, P1)
    t = (w[0] * v[1] - w[1] * v[0]) / (u[0] * v[1] - u[1] * v[0])
    return (P1[0] + t * u[0], P1[1] + t * u[1])


@sprawdza(R + "1")
def _():
    bliskie(math.log(5, 3) * math.log(7, 5) * math.log(3, 7), 1)


@sprawdza(R + "2")
def _():
    bliskie(1.5**100 * (2 / 3) ** 100, 1)


@sprawdza(R + "3")
def _():
    takie_same(zera(lambda x: x**5 + x**3 + x, -5, 5), [0])


@sprawdza(R + "4")
def _():
    bliskie(2 * c(pi / 12) ** 2 - 1, sq(3) / 2)


@sprawdza(R + "5")
def _():
    _x, v = minimum(lambda x: math.hypot(x + 1, (-5 - 3 * x) / 4 - 2), -10, 10)
    bliskie(v, 2)


@sprawdza(R + "6")
def _():
    a, b = 3 + sq(7), 3 - sq(7)
    bliskie(a * b, 2)
    bliskie(a**3 + b**3, 180)


@sprawdza(R + "7")
def _():
    n = 10**7
    bliskie((n - 1) ** 2 / ((2 * n - 2) ** 2 + (6 * n + 3) ** 2), 1 / 40, 1e-5)


@sprawdza(R + "8")
def _():
    _x, v = minimum(lambda x: 2 * ((x + 4) ** 2 - 120) + 6, -20, 20)
    bliskie(-v, 234)


@sprawdza(R + "9")
def _():
    k = sq(5)
    bliskie(sum(k * ((k - 1) / k) ** n for n in range(400)), 5)


@sprawdza(R + "10")
def _():
    f = lambda x: 2 * c(2 * x) * c(5 * x) - c(7 * x) - 0.5
    takie_same(zera(f, 0, pi), [pi / 9, 5 * pi / 9, 7 * pi / 9])


@sprawdza(R + "11")
def _():
    def war(m):
        d = (4 * m + 2) ** 2 - 4 * (4 * m * m + 4 * m - 3)
        x1, x2 = (4 * m + 2 - sq(d)) / 2, (4 * m + 2 + sq(d)) / 2
        return x1 + x2 - abs(x1 - x2)

    takie_same(zera(war, -10, 10), [0.5])


@sprawdza(R + "12")
def _():
    for _i in range(20000):
        x, y, z = (random.uniform(-9, 9) for _j in range(3))
        assert 3 * (x * x + y * y + z * z) + 4 * (x * y + x * z + y * z) >= -1e-9


@sprawdza(R + "13")
def _():
    r = [x for x in itertools.product(range(1, 7), repeat=3) if x.count(6) == 1]
    bliskie(sum(sum(x) % 2 == 0 for x in r) / len(r), 13 / 25)


@sprawdza(R + "14")
def _():
    kat_ = lambda a, b: math.acos((a * a + b * b - 400) / (2 * a * b))
    bliskie(kat_(24, 20) + kat_(15, 7), pi)


@sprawdza(R + "15")
def _():
    B, C, D = (4, -2), (12, 4), (8, 6)
    assert tuple(B[i] + D[i] for i in range(2)) == C
    assert ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2) == (8, 1)
    assert ((D[0] + C[0]) / 2, (D[1] + C[1]) / 2) == (10, 5)


@sprawdza(R + "16")
def _():
    w = [(0, 0, 12), (12, 0, 3), (12, 4, 0), (4, 12, 0), (0, 12, 3)]
    for p in w:
        bliskie(p[0] + p[1] + 4 * p[2] / 3, 16)
    bliskie(sum(math.dist(w[i], w[(i + 1) % 5]) for i in range(5)), 40 + 8 * sq(2))


@sprawdza(R + "17")
def _():
    x, v = minimum(lambda x: -x * (x + 3) * (10 - 2 * x), 0, 5)
    bliskie(x, 3, 1e-5)
    bliskie(-v, 72)


S_ = "probna-nowa-era-2018#"


@sprawdza(S_ + "1")
def _():
    f = lambda x: abs((x + 2) ** 2 - 3)
    takie_same(zera(lambda x: f(x) - 3 - 1e-9, -10, 6), [-2 - sq(6), -2 + sq(6)])
    bliskie(f(-2), 3)  # trzeci, styczny punkt


@sprawdza(S_ + "2")
def _():
    f = lambda x: x**3 - 6 * x * x + 9 * x
    assert all(f(1 + (i + 1) / 100) < f(1 + i / 100) for i in range(200))


@sprawdza(S_ + "3")
def _():
    n = 10**6
    bliskie(3 * n * (n * n - 1) / (2 * n + 1) ** 3, 3 / 8, 1e-5)


@sprawdza(S_ + "4")
def _():
    bliskie(sum(4 * 0.5**n for n in range(80)), 8)


@sprawdza(S_ + "5")
def _():
    for t in (0.3, 2.0, 4.1):
        x, y = -2 + 2 * c(t) + 3, 1 + 2 * s(t) - 2
        bliskie(x * x + y * y - 2 * x + 2 * y - 2, 0, 1e-9)


@sprawdza(S_ + "6")
def _():
    C = pi - math.asin(4 / 5) - math.asin(2 * sq(2) / 3)
    assert int(c(C) * 1000) == 554
    bliskie(c(C), (8 * sq(2) - 3) / 15)


@sprawdza(S_ + "7")
def _():
    r = 3 * sq(5) / 2
    b = math.asin(sq(5) / 3)
    A, C = (r, 0), (r * c(2 * b), r * s(2 * b))
    bliskie(math.dist(A, C), 5)


@sprawdza(S_ + "8")
def _():
    for _i in range(20000):
        x = random.uniform(-10, 10)
        assert x**4 - 4 * x**3 - 2 * x * x + 12 * x + 9 >= -1e-9


@sprawdza(S_ + "9")
def _():
    a = lambda n: 1 / sum(1 / math.log(n + 1, k) for k in range(2, 2019))
    bliskie(sum(a(n) for n in range(1, 2018)), 1, 1e-8)


@sprawdza(S_ + "10")
def _():
    z = zera(lambda x: 2 * s(x) ** 2 - c(2 * x) - 1, 0, 32 * pi, 100000)
    assert len(z) == 64
    bliskie(sum(z), 1024 * pi, 1e-5)


@sprawdza(S_ + "11")
def _():
    n = sum(w[-1] in "24" and w.count("3") == 3 and "5" in w for w in map("".join, itertools.product("12345", repeat=8)))
    bliskie(n / 5**8, 98 / 3125)


@sprawdza(S_ + "12")
def _():
    a = pi / 12
    ab, ce = 8 * s(a), 4 * c(a)
    # D: przecięcie CS (60° od C) z płaszczyzną przez AB (75° od E)
    D = przec((0, 0), (c(pi / 3), s(pi / 3)), (ce, 0), (-c(5 * pi / 12), s(5 * pi / 12)))
    bliskie(ab * math.dist(D, (ce, 0)) / 2, 2 * sq(6))


@sprawdza(S_ + "13")
def _():
    def war(m):
        a, b, cc = 2 * m - 1, -2 * (m + 1), m - 1
        d = b * b - 4 * a * cc
        return a != 0 and d > 0 and sq(d) / abs(a) <= 4 + 1e-9

    siatka(war, lambda m: 0 < m <= 4 / 17 or 1 <= m < 5, -2, 7, [4 / 17, 1, 0.5], 1800)


@sprawdza(S_ + "14")
def _():
    for t in (1, -1, sq(17), -sq(17)):
        bliskie(abs(5 / 2 - t * t / 2) / math.hypot(t, 1), sq(2))


@sprawdza(S_ + "15")
def _():
    def dl(a):
        x1, x2 = 1 / a, -4 / a
        for x in (x1, x2):
            bliskie(a * a * x + 3 * a, 4 / x)
        return math.dist((x1, 4 / x1), (x2, 4 / x2))

    a, v = minimum(dl, -5, -0.2)
    bliskie(a, -1, 1e-5)
    bliskie(v, 5 * sq(2))


T = "probna-nowa-era-2019#"


@sprawdza(T + "1")
def _():
    bliskie(4 ** math.log(1 / (sq(2) - 1), 2), 3 + 2 * sq(2))


@sprawdza(T + "2")
def _():
    w = [abs(x - abs(x)) / x for x in (-3, -0.5, 0.5, 7)]
    assert max(w) == 0 and min(w) < 0


@sprawdza(T + "3")
def _():
    a = 1.0
    for _i in range(99):
        a *= 99 ** (1 / 3)
    bliskie(a / 99.0**33, 1)


@sprawdza(T + "4")
def _():
    f = lambda d: abs(c(math.radians(d)) + c(math.radians(3 * d)) + c(math.radians(5 * d)))
    takie_same([d for d in range(0, 721) if abs(f(d) - 3) < 1e-9], list(range(0, 721, 180)))


@sprawdza(T + "5")
def _():
    n = 10**12
    bliskie(2 * (sq(n + 100 * sq(n) + 5) - sq(n - sq(n) + 200)), 101, 0.01)


@sprawdza(T + "6")
def _():
    for x in (-1, -5):
        assert x**4 - 26 * x * x + 25 == 0


@sprawdza(T + "7")
def _():
    # mały analog: 2k+1 liczb ma (k+1)!·k! dobrych permutacji
    for k in (2, 3):
        n = sum(all(a * b % 2 == 0 for a, b in zip(p, p[1:])) for p in itertools.permutations(range(1, 2 * k + 2)))
        assert n == math.factorial(k + 1) * math.factorial(k)


@sprawdza(T + "8")
def _():
    a = 1.7
    bliskie(pole_wielokata([(0, 0), (a, 0), (a, 2 * a), (0, 2 * a)]), a * a + a * a)


@sprawdza(T + "9")
def _():
    A, B, D = (0, 0), (2, 0), (0.5, sq(3) / 2)
    bliskie(math.dist(B, D), sq(3))
    bliskie(math.dist(A, (2, D[1])), sq(19) / 2)


@sprawdza(T + "10")
def _():
    n = sum(a * q**4 <= 100 for a in range(1, 101) for q in range(2, 101))
    assert n == 7 and comb(100, 5) == 75287520


@sprawdza(T + "11")
def _():
    for al in range(1, 180):
        for be in range(1, 180 - al):
            if 90 in (al, be):
                continue
            x, y = math.radians(al), math.radians(be)
            if abs(s(x) ** 2 / s(y) ** 2 - math.tan(x) / math.tan(y)) < 1e-9:
                assert al == be or al + be == 90, (al, be)


@sprawdza(T + "12")
def _():
    X = (2, -2)
    f = lambda p: tuple(X[i] + 2 * (p[i] - X[i]) for i in range(2))
    assert f((3, 2)) == (4, 6) and f((-3, 3)) == (-8, 8)
    for t in (0.0, 1.0, 4.0):
        x, y = f((5 + c(t), s(t)))
        bliskie((x - 8) ** 2 + (y - 2) ** 2, 4)


@sprawdza(T + "13")
def _():
    def war(m):
        a, d = 1 - m, 16 + 4 * (1 - m) * (m + 2)
        if a == 0 or d <= 0:
            return False
        return all((-4 + z * sq(d)) / (2 * a) > 0 for z in (-1, 1))

    siatka(war, lambda m: 1 < m < 2, -5, 5, [1, 2], 2000)


@sprawdza(T + "14")
def _():
    for C in ((3, -1), (-1, 1)):
        bliskie(pole_wielokata([(5, 3), (1, 0), C]), 5)
        bliskie(il(minus((1, 0), C), (1, 2)), 0)


@sprawdza(T + "15")
def _():
    f = lambda p: (1 - 1 / (p + 1)) / (1 + 1 / (p + 1))
    bliskie(f(-3), 3)
    bliskie(pochodna(f, -3), 2, 1e-5)


@sprawdza(T + "16")
def _():
    x, v = minimum(lambda x: -(3 * x * x - x**6), 0, sq(sq(3)))
    bliskie(x, 1, 1e-5)
    bliskie(-v, 2)
