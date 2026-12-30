from audyt import *

pi, sq = math.pi, math.sqrt
comb = math.comb


@sprawdza("stara-2023-maj#1")
def _():
    bliskie(((1 + 1e-7) ** 3 - 1) / (1e-7 * (3 + 1e-7)), 1, 1e-5)


@sprawdza("stara-2023-maj#2")
def _():
    bliskie(math.dist((4, -5), (-4, -20)), 17)


@sprawdza("stara-2023-maj#3")
def _():
    # łuki: AB=2*35, BD = 360 - 2*BAD
    bad = 180 - 110
    abd = 180 - bad - 35
    assert 180 - abd == 105


@sprawdza("stara-2023-maj#4")
def _():
    ile = sum(a * b % 2 == 0 for a, b in itertools.combinations(range(1, 14), 2))
    assert ile == comb(13, 2) - comb(7, 2)


@sprawdza("stara-2023-maj#5")
def _():
    takie_same(zera(lambda x: 7 * x**3 - 9 * x * x + 9 * x - 2, -10, 10), [2 / 7])
    assert int(2 / 7 * 1000) == 285


@sprawdza("stara-2023-maj#8")
def _():
    kule = "BBBBBCC"
    w = [kule[k] == "C" for i, j in itertools.combinations(range(7), 2) for k in range(7) if k not in (i, j)]
    bliskie(sum(w) / len(w), 2 / 7)


@sprawdza("stara-2023-maj#12")
def _():
    f = lambda x: 3 * math.sin(x) ** 2 - math.sin(2 * x) ** 2
    for x in (pi, 7 * pi / 6, 11 * pi / 6, 2 * pi):
        bliskie(f(x), 0, 1e-9)
    for i in range(1, 100000):
        x = pi + pi * i / 100000
        if min(abs(x - p) for p in (pi, 7 * pi / 6, 11 * pi / 6, 2 * pi)) > 0.01:
            assert abs(f(x)) > 1e-6


@sprawdza("stara-2023-maj#16")
def _():
    pole = lambda m: 0.5 * m * 2 * m / (m - 4)
    for m in (5, 8, 20):
        C = (-m / (m - 4), 2 * m / (m - 4))
        bliskie((C[0] - m) * 2, (3 - m) * C[1])
    x, v = minimum(pole, 4.001, 100)
    bliskie(x, 8, 1e-4)
    bliskie(v, 16)


@sprawdza("stara-2023-czerwiec#1")
def _():
    bliskie(math.log(3, sq(2)) * math.log(2, sq(3)), 4)


@sprawdza("stara-2023-czerwiec#2")
def _():
    bliskie((4**2 + 5**2 - 6**2) / 40, 1 / 8)


@sprawdza("stara-2023-czerwiec#3")
def _():
    assert 5 * (-8) - 3 * 4 + 2 * (-2) - 7 == -63


@sprawdza("stara-2023-czerwiec#4")
def _():
    f = lambda x: x + 1 if x <= 0 else 1
    assert f(-2 / 2) == 0 and f(5 / 2) == 1


@sprawdza("stara-2023-czerwiec#5")
def _():
    n = 1e7
    bliskie((4 * n**3 - 2 * n + 1) / (3 * n**3 - n * n - 2 * n + 3), 4 / 3, 1e-6)


@sprawdza("stara-2023-czerwiec#11")
def _():
    def p(n):
        return (n - 2) / n * (n - 3) / n + 2 / n * (n - 1) / n

    assert [n for n in range(3, 1000) if abs(p(n) - 0.74) < 1e-12] == [10]


@sprawdza("stara-2023-czerwiec#15")
def _():
    M, N = (6, 3), (2, -1)
    for P in (M, N):
        for S in ((6, -1), (2, 3)):
            bliskie(math.dist(P, S), 4)
    for K in ((-6, 11), (14, -9)):
        bliskie(abs((M[0] - K[0]) * (N[1] - K[1]) - (M[1] - K[1]) * (N[0] - K[0])) / 2, 40)
        bliskie(K[1], -K[0] + 5)


@sprawdza("stara-2024-maj#1")
def _():
    bliskie(abs(5 * 6 - 12 * 2 + 1) / 13, 7 / 13)


@sprawdza("stara-2024-maj#2")
def _():
    takie_same(zera(lambda x: abs(2 * x - 4) - 3 * x - 1, -50, 50), [0.6])


@sprawdza("stara-2024-maj#3")
def _():
    f = lambda x: abs(-((x + 2) ** 3) + 5)
    bliskie(f(5 ** (1 / 3) - 2), 0, 1e-9)
    assert f(100) > 1e5


@sprawdza("stara-2024-maj#4")
def _():
    x, a = 1e7, 15
    bliskie((1 + 3 * a + 2 * a * x + a * x**3) / (3 + 4 * x + 5 * x * x + 5 * x**3), 3, 1e-5)


@sprawdza("stara-2024-maj#5")
def _():
    for x in (-2, 0, 1, 3):
        assert 8 * x**3 + 14 * x * x + 5 * x + 3 == (2 * x + 3) * (4 * x * x + x + 1)


@sprawdza("stara-2024-maj#7")
def _():
    for a, b, k in ((2, 3, 1.5), (5, 1, 0.4)):
        t = 1.1
        u = (math.cos(t), math.sin(t))
        A, C = (-a, 0), (k * b, 0)  # AS=a, CS=k*b
        B, D = (b * u[0], b * u[1]), (-k * a * u[0], -k * a * u[1])  # BS=b, DS=k*a
        kat = lambda P, X, Y: math.acos(((X[0] - P[0]) * (Y[0] - P[0]) + (X[1] - P[1]) * (Y[1] - P[1])) / math.dist(P, X) / math.dist(P, Y))
        bliskie(kat(B, A, D), kat(C, A, D))


@sprawdza("stara-2024-maj#10")
def _():
    ile = sum(all(p[i] > p[i + 1] for i in range(5)) for p in itertools.product(range(1, 9), repeat=6))
    bliskie(ile / 8**6, 7 / 65536)


@sprawdza("stara-2024-maj#12")
def _():
    f = lambda x: math.sin(2 * x) + math.cos(2 * x) - 1 - math.sin(x) + math.cos(x)
    takie_same(zera(f, 0.001, 2 * pi - 0.001), [pi / 4, 7 * pi / 6, 5 * pi / 4, 11 * pi / 6])


@sprawdza("stara-2024-maj#13")
def _():
    a, b, c = 17, 8 + 15 * sq(3), 30
    s = (a + b + c) / 2
    pole = sq(s * (s - a) * (s - b) * (s - c))
    bliskie(a * b * c / (4 * pole), 17)
    bliskie(math.acos((b * b + c * c - a * a) / (2 * b * c)), pi / 6)


@sprawdza("stara-2024-czerwiec#1")
def _():
    bliskie(81 ** (3 * math.log(6) / math.log(27)), 1296)


@sprawdza("stara-2024-czerwiec#2")
def _():
    bliskie((2 - 4 * sq(3)) ** 3 - (2 + 4 * sq(3)) ** 3, -480 * sq(3))


@sprawdza("stara-2024-czerwiec#3")
def _():
    bliskie(2 * pi * 4 * sq(6) / (2 * 2 * sq(6) / 7), 14 * pi)


@sprawdza("stara-2024-czerwiec#4")
def _():
    bliskie(pochodna(lambda x: 2 * x**3 + 4 * x * x - 9, -2), 8)


@sprawdza("stara-2024-czerwiec#5")
def _():
    n = 1e8
    w = (15 * n + 24) / (2 * sq(3 * n * n + 4 * n - 2))
    assert int(w * 100) == 433


@sprawdza("stara-2024-czerwiec#15")
def _():
    for a, b in ((8, 4), (10, 3)):
        x = (a + b) / 2
        h = sq(100 - x * x)
        bliskie(math.dist((0, 0), ((a + b) / 2, h)), 10)
    x, v = minimum(lambda x: -x * sq(100 - x * x), 0, 10)
    bliskie(x, 5 * sq(2), 1e-5)
    bliskie(v, -50)


@sprawdza("stara-2025-maj#1")
def _():
    z = zera(lambda x: x**3 + 5 * x * x - 7 * x - 11, -20, 20)
    assert len(z) == 3
    bliskie(sum(z), -5, 1e-6)


@sprawdza("stara-2025-maj#2")
def _():
    for i in range(-1000, 1001):
        x = i / 100
        assert ((x * x + 5 * x + 6) / (x * x + 9) > 0) == (x < -3 or x > -2)


@sprawdza("stara-2025-maj#3")
def _():
    bliskie(math.cos(7 * pi / 6) * math.tan(4 * pi / 3), -1.5)


@sprawdza("stara-2025-maj#4")
def _():
    x = 2 + 1e-6
    bliskie((x**3 - 8) / (2 * x * x + 2 * x - 12), 6 / 5, 1e-5)


@sprawdza("stara-2025-maj#5")
def _():
    s = math.asin(18 / 54)
    d = math.dist((0, 0), (9 + 6 * math.cos(s), 6 * math.sin(s)))
    assert int(d * 10) == 147


@sprawdza("stara-2025-czerwiec#1")
def _():
    W = lambda x: (2 * sq(3) * x - x * x + 1) ** 2
    e = W(0)
    h = 1e-3
    bliskie((W(h) + W(-h) - 2 * e) / (2 * h * h), 10, 1e-4)


@sprawdza("stara-2025-czerwiec#2")
def _():
    for x in (-2, 0, 3):
        assert (x - 1) ** 2 + (x - 1) == x * x - x


@sprawdza("stara-2025-czerwiec#3")
def _():
    f = lambda x: abs(x * x - x)
    for m, ile in ((0.1, 4), (0.5, 2), (2, 2)):
        assert len(zera(lambda x: f(x) - m, -5, 5)) == ile


@sprawdza("stara-2025-czerwiec#4")
def _():
    bliskie(sq(1e12 + 1) / -1e6, -1)


@sprawdza("stara-2025-czerwiec#5")
def _():
    p = sum(([1] * 4 + [0] * 7 if k >= 5 else [1] * 8 + [0] * 3).count(1) / 11 for k in range(1, 7)) / 6
    bliskie(p, 20 / 33)


@sprawdza("stara-2026-maj#1")
def _():
    bliskie(pochodna(lambda x: x * x + 4, 2), 4)
    assert 4 * (0 - 2) + 8 == 0


@sprawdza("stara-2026-maj#2")
def _():
    bliskie(sum(0.75 * (2 / 3) ** i for i in range(200)), 9 / 4)


@sprawdza("stara-2026-maj#3")
def _():
    assert min(n for n in range(1, 200) if abs((2 * n - 5) / (3 * n + 2) - 2 / 3) < 1 / 20) == 42


@sprawdza("stara-2026-maj#4")
def _():
    y = 1.7
    x = y ** (-2026 / 2025)
    bliskie(math.log(x, x * y), 2026, 1e-6)
    bliskie(math.log(x * y, y), -1 / 2025, 1e-9)


@sprawdza("stara-2026-maj#5")
def _():
    a = sq(2)
    for _i in range(9):
        a = 4 / a
    bliskie(a, 2 * sq(2))
    assert int(a * 1000) % 1000 == 828
