from audyt import *
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
comb = math.comb


# --- próbna marzec 2021
@sprawdza("probna-2021-marzec#1")
def _():
    bliskie(math.log(9, 2), 1 / math.log(sq(2), 3))


@sprawdza("probna-2021-marzec#2")
def _():
    bliskie(0.1 / (0.1 + 3 / 16), 8 / 23)


@sprawdza("probna-2021-marzec#3")
def _():
    f = lambda x: x**4 - 3 * x**3 + x * x + x + 5
    bliskie(f(1), 5)
    bliskie(pochodna(f, 1), -2, 1e-5)


@sprawdza("probna-2021-marzec#4")
def _():
    q = 1 / sq(3)
    bliskie(sum(q**i - (-q) ** i for i in range(200)), sq(3))


@sprawdza("probna-2021-marzec#5")
def _():
    def ile(n, s):
        d = {0: 1}
        for _i in range(n):
            e = {}
            for k, v in d.items():
                for c in range(1, 10):
                    e[k + c] = e.get(k + c, 0) + v
            d = e
        return d.get(s, 0)

    assert ile(10, 13) == 220


@sprawdza("probna-2021-marzec#6")
def _():
    for _i in range(100000):
        x, y = 2 + random.uniform(1e-6, 20), random.uniform(-30, 30)
        assert 5 * x * x - 6 * x * y + 3 * y * y - 2 * x - 4 > 0


@sprawdza("probna-2021-marzec#7")
def _():
    f = lambda x: math.sin(x + pi / 4) * math.cos(x + pi / 4) - sq(2) / 4
    trig(f, 0, pi, [pi / 8, 7 * pi / 8])


@sprawdza("probna-2021-marzec#8")
def _():
    for a, b in ((3, 4), (1, 7)):
        k = (a * b / 2) / (a * a + b * b)
        bliskie(a / b + b / a, 1 / (2 * k))


@sprawdza("probna-2021-marzec#9")
def _():
    R = 5 * sq(2)
    A, B, C, D = 45, 120, 135, 60
    bliskie(2 * R * math.sin(math.radians(A)), 10)
    iloczyn = 1
    for k in (A, B, C, D):
        iloczyn *= math.sin(math.radians(k))
    bliskie(iloczyn, 3 / 8)


@sprawdza("probna-2021-marzec#10")
def _():
    W = lambda x: x**4 - 5 * x**3 + 4 * x * x
    assert (W(2), W(3), W(4)) == (-8, -18, 0)


@sprawdza("probna-2021-marzec#11")
def _():
    A, B, F = (0, 0, 0), (4, 0, 0), (2, 2 * sq(3), 6)
    u, v = minus(A, F), minus(B, F)
    bliskie(math.sin(math.acos(il(u, v) / math.hypot(*u) / math.hypot(*v))), 4 * sq(3) / 13)


@sprawdza("probna-2021-marzec#12")
def _():
    a, b, c, d = -36, 144, 324, 504
    assert b - a == c - b == d - c > 0 and d * d == 2 * (a * a + b * b + c * c) and b * b == (a + 100) * c


@sprawdza("probna-2021-marzec#13")
def _():
    for b in (1 - sq(2), 1, 1 + sq(2)):
        W = [(b - b, b), (2 - b, 2), (2 - 2 * b, 2), (b - 2 * b, b)]
        bliskie(pole_wielokata(W), 1)


@sprawdza("probna-2021-marzec#14")
def _():
    def war(a):
        _d, x = kw(1, -2 * a, a**3 - 2 * a)
        return bool(x) and len(x) == 2 and x[0] != x[1] and min(x) > 0

    siatka(war, lambda a: sq(2) < a < 2, -5, 5, pomin=(sq(2), 2, 0, -1))


@sprawdza("probna-2021-marzec#15")
def _():
    x, v = minimum(lambda x: pole_wielokata([(x, 9 / x**4), (-x, 9 / x**4), (0, -1 / 3)]), 0.5, 20)
    bliskie(x, 3, 1e-5)
    bliskie(v, 4 / 3)


# --- lipiec 2020
@sprawdza("2020-lipiec#1")
def _():
    takie_same(zera(lambda x: x**3 - x * x - x - 2, -10, 10), [2])


@sprawdza("2020-lipiec#2")
def _():
    x = 1e7
    assert abs((x**3 + 8) / (x * x - 4) - x) < 1e-5


@sprawdza("2020-lipiec#3")
def _():
    for x in (-2, 0.3, 4):
        bliskie(pochodna(lambda t: (3 * t + 1) / (t * t + 1), x), (-3 * x * x - 2 * x + 3) / (x * x + 1) ** 2, 1e-5)


@sprawdza("2020-lipiec#4")
def _():
    bliskie(1 / (sq(3) + sq(2) + 1), (2 + sq(2) - sq(6)) / 4)


@sprawdza("2020-lipiec#5")
def _():
    q = 1 / 7
    a = 2 * (1 - q)
    bliskie(sum(a * q**i for i in range(100)), 2)
    bliskie(sum((a * q**i) ** 2 for i in range(100)), 3)


@sprawdza("2020-lipiec#6")
def _():
    a = [2]
    for n in (1, 2):
        a.append((a[-1] - n * n) / 3)
    bliskie(sum(a), 10 / 9)


@sprawdza("2020-lipiec#7")
def _():
    O = lambda t: (math.cos(t), math.sin(t))
    A, B, C, D = O(3.6), O(5.8), O(0.9), O(2.2)

    def kat(P, X, Y):
        u, v = minus(X, P), minus(Y, P)
        return math.acos(il(u, v) / math.hypot(*u) / math.hypot(*v))

    bliskie(kat(D, A, B), kat(C, A, B))
    bliskie(kat(A, B, C), kat(D, B, C))


@sprawdza("2020-lipiec#8")
def _():
    for n in range(-999, 1000, 2):
        assert (n**5 - 3 * n**4 - n + 3) % 16 == 0


@sprawdza("2020-lipiec#9")
def _():
    f = lambda x: 4 * math.sin(x) ** 3 + math.sin(2 * x) - 2 * math.sin(x) ** 2 * (2 * math.cos(x) + 1)
    pkt = [0, pi / 6, pi / 4, 5 * pi / 6, pi, 5 * pi / 4, 2 * pi]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    takie_same(zera(f, 0.01, 2 * pi - 0.01), pkt[1:-1])


@sprawdza("2020-lipiec#10")
def _():
    a, N = 3.0, 7.0
    for t in (2 / 3, 3):
        b = a**t
        bliskie(math.log(N, a * a * b), 3 / 20 * (math.log(N, a) + math.log(N, b)))


@sprawdza("2020-lipiec#11")
def _():
    def war(m):
        a, b, c = m * m + 4 * m - 5, 2 - 2 * m, 2
        if abs(a) < 1e-12:
            return abs(b) < 1e-12 and c > 0
        return a > 0 and b * b - 4 * a * c < 0

    siatka(war, lambda m: m < -11 or m >= 1, -20, 8, pomin=(-11,))


@sprawdza("2020-lipiec#12")
def _():
    A, B, C, D = (-2, 6), (27 / 4, 17 / 2), (10, 0), (5 / 4, -5 / 2)
    bliskie(pole_wielokata([A, B, C, D]), 82.5)
    for P, Q in ((A, B), (B, C), (C, D)):
        bliskie(math.dist(P, Q), math.dist(D, A))
    for P in (B, D):
        bliskie(2 * P[0] - P[1] - 5, 0)


@sprawdza("2020-lipiec#13")
def _():
    ile = 0
    for p in itertools.product((1, 2, 4, 7), repeat=7):
        ile += math.prod(p) == 28
    assert ile == 147


@sprawdza("2020-lipiec#14")
def _():
    a, c = 1.0, 5 / 6
    s = sq(1 - c * c)
    A, B, D = (0, 0), (a, 0), (a * c, a * s)
    N = (2 * a / 3, 0)
    bliskie(math.dist(D, N), math.dist(D, B))
    C = (a + a * c, a * s)
    bliskie(pole_wielokata([A, N, D]), pole_wielokata([A, B, C, D]) / 3)


@sprawdza("2020-lipiec#15")
def _():
    d = 1.0
    x, v = minimum(lambda x: -2 / 3 * x * x * sq(d * d - 2 * d * x), 0, d / 2)
    bliskie(x * sq(2), 2 * sq(2) / 5, 1e-5)
    bliskie(-v, 8 * sq(5) / 375)


# --- czerwiec 2020
@sprawdza("2020-czerwiec#1")
def _():
    W = lambda x: x**2019 - 3 * x**2000 + 2 * x + 6
    assert W(1) == 6 and W(-1) == 0


@sprawdza("2020-czerwiec#2")
def _():
    n = 1e8
    bliskie((3 * n * n + 7 * n - 5) / (11 - 5 * n + 5 * n * n), 0.6, 1e-6)


@sprawdza("2020-czerwiec#3")
def _():
    bliskie(1 / 6 * 0.3 + 5 / 6 * 0.1, 2 / 15)


@sprawdza("2020-czerwiec#4")
def _():
    bliskie(comb(4, 2) * sq(2) ** 2 * sq(3) ** 2, 36)


@sprawdza("2020-czerwiec#5")
def _():
    k = [(a * a + b * b - c * c) / (2 * a * b) for a, b, c in ((3, 2.4, 1), (3, 1, 2.4), (1, 2.4, 3))]
    assert int(max(k) * 1000) == 955


@sprawdza("2020-czerwiec#6")
def _():
    def war(a):
        c = (a - 1) ** 2 - 4
        return c > 0 and 5 - c > 0 and 5 + c > 0

    siatka(war, lambda a: -2 < a < -1 or 3 < a < 4, -6, 8, pomin=(-2, -1, 3, 4))


@sprawdza("2020-czerwiec#7")
def _():
    A, B, C, D = (-4, 0), (4, 0), (0, sq(20)), (0, 0)
    bliskie(math.dist(A, C), 6)
    u = minus(C, A)
    t = il(minus(D, A), u) / il(u, u)
    M = (A[0] + t * u[0], A[1] + t * u[1])
    bliskie(math.dist(D, M), C[1] * 2 / 3)
    bliskie(math.dist(A, M) / math.dist(M, C), 4 / 5)


@sprawdza("2020-czerwiec#8")
def _():
    for b in (0.1, 1, 7):
        x = zera(lambda a: a * a + 2 * a - 4 * b * b - 4 * b, 0, 100)
        takie_same(x, [2 * b])


@sprawdza("2020-czerwiec#9")
def _():
    trig(lambda x: 3 * math.cos(2 * x) + 10 * math.cos(x) ** 2 - 24 * math.sin(x) + 3, 0, 2 * pi, [pi / 6, 5 * pi / 6])


@sprawdza("2020-czerwiec#10")
def _():
    b = [0.75 + 0.75 * i for i in range(4)]
    a1, a2, a3 = b[3], b[1], b[0]
    bliskie(a1, 3)
    bliskie(a2 * a2, a1 * a3)
    bliskie(a1 + a2 + a3, 21 / 4)


@sprawdza("2020-czerwiec#11")
def _():
    def f(m):
        _d, x = kw(1, -(3 * m + 2), 2 * m * m + 7 * m - 15)
        return 2 * x[0] ** 2 + 5 * x[0] * x[1] + 2 * x[1] ** 2 - 2

    for m in (0.25, -1.8):
        bliskie(f(m), 0, 1e-8)


@sprawdza("2020-czerwiec#12")
def _():
    S = (5.5, 4.5)
    for t in (0, 1.3, 4):
        P = (4 + sq(17) * math.cos(t), 3 + sq(17) * math.sin(t))
        Q = (S[0] - 3 * (P[0] - S[0]), S[1] - 3 * (P[1] - S[1]))
        bliskie((Q[0] - 10) ** 2 + (Q[1] - 9) ** 2, 153)
    x = zera(lambda x: x * x + (10 - x) ** 2 - 8 * x - 6 * (10 - x) + 8, 0, 10)
    bliskie(sum(x) / 2, 5.5)


@sprawdza("2020-czerwiec#13")
def _():
    # rozkłady liczby jedynek i dwójek pozycja po pozycji
    d = {(0, 0): 1}
    for poz in range(7):
        e = {}
        for (j, k), v in d.items():
            for c in range(1 if poz == 0 else 0, 10):
                klucz = (j + (c == 1), k + (c == 2))
                e[klucz] = e.get(klucz, 0) + v
        d = e
    assert d[(3, 2)] == 12960


@sprawdza("2020-czerwiec#14")
def _():
    # trapez: AD=10, BC=16, kąt B=30, opisany na okręgu (AB+CD=26)
    b = 16 + 4 * sq(3)
    A, B, C, D = (0, 0), (b, 0), (b - 8 * sq(3), 8), (6, 8)
    bliskie(math.dist(A, D), 10)
    bliskie(math.dist(B, C), 16)

    def odl(P, X, Y):
        return 2 * pole_wielokata([P, X, Y]) / math.dist(X, Y)

    x = zera(lambda x: odl((x, 4), A, D) - 4, 2, 15)[-1]
    for X, Y in ((A, B), (B, C), (C, D), (D, A)):
        bliskie(odl((x, 4), X, Y), 4, 1e-6)
    bliskie(pole_wielokata([A, B, C, D]) * (4 * 9 / 2) / 3, 624)


@sprawdza("2020-czerwiec#15")
def _():
    w, v = minimum(lambda w: (w + 0.6) * (60 / w + 1), 0.5, 50)
    bliskie(w, 6, 1e-4)


# --- próbna kwiecień 2020
@sprawdza("probna-2020-kwiecien#1")
def _():
    bliskie(math.log(2, sq(2)) * math.log(sq(3), 2) * math.log(4, sq(3)), 4)


@sprawdza("probna-2020-kwiecien#2")
def _():
    bliskie(math.dist((3, -7), (12, 5)), 25 - 10)


@sprawdza("probna-2020-kwiecien#3")
def _():
    bliskie(sq((1 - sq(2)) ** 2) + sq((2 - sq(2)) ** 2), 1)


@sprawdza("probna-2020-kwiecien#4")
def _():
    ile = [sum(abs(a * x + b) < 2 for x in range(-99, 99)) for a, b in ((0.75, 5), (4 / 3, 5), (0.6, 4), (0.8, 3))]
    assert [i == 3 for i in ile] == [False, True, False, False], ile


@sprawdza("probna-2020-kwiecien#5")
def _():
    bliskie(pochodna(lambda x: x * x / (x - 1), 6), 0.96, 1e-5)


@sprawdza("probna-2020-kwiecien#6")
def _():
    for beta in (0.2, 0.6, 1.0):
        a, b, c = math.sin(2 * beta), math.sin(beta), math.sin(pi - 3 * beta)
        bliskie(a * a - b * b, c * b)


@sprawdza("probna-2020-kwiecien#7")
def _():
    for i in range(1, 1000):
        al = i / 1000 * pi / 2
        assert math.sin(pi / 12 - al) * math.cos(pi / 12 + al) < 0.25


@sprawdza("probna-2020-kwiecien#8")
def _():
    takie_same(zera(lambda x: -(x**8 + x * x - 2 * (x**4 + x - 1)), -3, 3), [])
    assert 1 + 1 == 2 * (1 + 1 - 1)
    for x in (-2, -1, 0, 0.5, 0.999, 1.001, 3):
        assert x**8 + x * x > 2 * (x**4 + x - 1)


@sprawdza("probna-2020-kwiecien#9")
def _():
    # liczba liczb o danej sumie cyfr, cyfra po cyfrze
    d = {0: 1}
    for poz in range(8):
        e = {}
        for s, v in d.items():
            for c in (0, 1, 3, 5, 7, 9):
                if poz or c:
                    e[s + c] = e.get(s + c, 0) + v
        d = e
    assert d[3] == 22 and sum(d.values()) == 1399680


@sprawdza("probna-2020-kwiecien#10")
def _():
    wyn = set()
    for a in range(-99, 100, 2):
        for q in range(-21, 22, 2):
            w = (a, a * q, a * q * q)
            if w[0] < w[1] < w[2] and w[1] - w[0] == w[2] - 4 - w[1]:
                wyn.add(a * q)
    assert wyn == {3}


@sprawdza("probna-2020-kwiecien#11")
def _():
    bliskie(sum(pi * (2.0 ** (11 - (2 * k - 1)) - 2.0 ** (11 - 2 * k)) for k in range(1, 60)), 2048 * pi / 3)


@sprawdza("probna-2020-kwiecien#12")
def _():
    W = [(0, 0), (12, 0), (6, 8), (0, 8)]
    bliskie(math.dist(W[1], W[2]), 10)
    bliskie(12 + 6, 8 + 10)
    bliskie(pole_wielokata(W), 72)


@sprawdza("probna-2020-kwiecien#13")
def _():
    A, B, C = (0, 25), (0, 0), (12, 9)
    a, b, c = math.dist(B, C), math.dist(C, A), math.dist(A, B)
    bliskie(a * a + b * b, c * c)

    def styk(P, Q, do_P):
        return (P[0] + (Q[0] - P[0]) * do_P / math.dist(P, Q), P[1] + (Q[1] - P[1]) * do_P / math.dist(P, Q))

    s = (a + b + c) / 2
    for punkt, P, Q, d in (((0, 10), A, B, s - a), ((8, 6), B, C, s - b), ((9, 13), C, A, s - c)):
        bliskie(math.dist(styk(P, Q, d), punkt), 0)


@sprawdza("probna-2020-kwiecien#14")
def _():
    def war(m):
        _d, x = kw(1, -3 * m, (m + 1) * (2 * m - 1))
        if not x or len(x) < 2 or abs(x[0] - x[1]) < 1e-9 or abs(x[0] * x[1]) < 1e-9:
            return False
        return 0 < 1 / x[0] + 1 / x[1] <= 2 / 3 + 1e-12

    siatka(war, lambda m: -0.25 <= m < 0 or m > 2, -5, 8, pomin=(-1, -0.25, 0, 0.5, 2))


@sprawdza("probna-2020-kwiecien#15")
def _():
    def V(x):
        return 6 * 6 * (10 - 2 * x) - (
            (6 - 2 * x) * (10 - 4 * x) * 6 + (6 - 2 * x) * (10 - 4 * x) * 6 + (6 - 2 * x) ** 2 * (10 - 2 * x)
            - 2 * (6 - 2 * x) ** 2 * (10 - 4 * x)
        )

    # prostopadłościan minus trzy tunele (wzór włączeń i wyłączeń)
    for x in (0.5, 1.3, 2.2):
        bliskie(V(x), 88 * x * x - 24 * x**3)
    x, v = minimum(lambda x: -(88 * x * x - 24 * x**3), 0, 2.5)
    bliskie(x, 22 / 9, 1e-5)
    bliskie(-v, 42592 / 243)
