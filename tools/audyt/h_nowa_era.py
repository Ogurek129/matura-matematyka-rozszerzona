from audyt import *
from a2019 import kat
from a2023 import il, minus, pole_wielokata
from a2024 import siatka

pi, sq, s, c = math.pi, math.sqrt, math.sin, math.cos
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
