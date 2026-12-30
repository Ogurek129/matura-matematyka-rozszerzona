from audyt import *
from a2019 import kat
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
comb = math.comb


# --- maj 2015
@sprawdza("2015-maj#1")
def _():
    takie_same([x for x in range(-30, 31) if abs(2 * x - 8) <= 10], list(range(-1, 10)))


@sprawdza("2015-maj#2")
def _():
    f = lambda x: x - 2 if x <= 0 else abs(abs(x + 3) - 4)
    takie_same([i / 10 for i in range(-300, 301) if abs(f(i / 10) - 1) < 1e-9], [2])


@sprawdza("2015-maj#3")
def _():
    bliskie((3 - 2 * sq(3)) ** 3, 135 - 78 * sq(3))


@sprawdza("2015-maj#4")
def _():
    assert max(2 * math.sin(i / 1000) + 3 * math.cos(i / 1000) for i in range(6284)) < 6


@sprawdza("2015-maj#5")
def _():
    _x, v = minimum(lambda x: math.hypot(x, 2 * x + 4), -5, 3)
    bliskie(v, 4 * sq(5) / 5)


@sprawdza("2015-maj#6")
def _():
    n = 1e6
    bliskie((11 * n**3 + 6 * n + 5) / (6 * n**3 + 1) - (2 * n * n + 2 * n + 1) / (5 * n * n - 4), 43 / 30, 1e-5)


@sprawdza("2015-maj#7")
def _():
    f = lambda x: (x + 1) * (x - 3)
    bliskie(f(6) / f(12), 7 / 39)


@sprawdza("2015-maj#8")
def _():
    _x, v = minimum(lambda x: x**4 - x * x - 2 * x + 3, -3, 3)
    assert v > 0


@sprawdza("2015-maj#9")
def _():
    O = lambda t: (math.cos(t), math.sin(t))
    A, B, C, D = O(2.9), O(4.0), O(5.3), O(0.4)

    def dwu(P, X, Y):
        u, v = minus(X, P), minus(Y, P)
        return tuple(u[i] / math.hypot(*u) + v[i] / math.hypot(*v) for i in range(2))

    def przec(P, u, Q, v):
        t = ((Q[0] - P[0]) * v[1] - (Q[1] - P[1]) * v[0]) / (u[0] * v[1] - u[1] * v[0])
        return (P[0] + t * u[0], P[1] + t * u[1])

    a, b, c, d = dwu(A, D, B), dwu(B, A, C), dwu(C, B, D), dwu(D, C, A)
    P, Q, R, S = przec(A, a, B, b), przec(A, a, D, d), przec(C, c, D, d), przec(B, b, C, c)
    bliskie(kat(P, S, Q) + kat(R, Q, S), 180, 1e-6)


@sprawdza("2015-maj#10")
def _():
    x = sq(253 / 13)

    def k(a, b):
        return math.acos((a * a + b * b - x * x) / (2 * a * b))

    bliskie(k(2, 3) + k(4, 5), pi)


@sprawdza("2015-maj#11")
def _():
    s = 0
    for pierwsza in [1] * 3 + [0] * 5:
        urna = [1] * 7 + [0] * 2 + [pierwsza] * 3
        par = list(itertools.combinations(urna, 2))
        s += sum(a and b for a, b in par) / len(par) / 8
    bliskie(s, 5 / 11)


@sprawdza("2015-maj#12")
def _():
    f = lambda x: x**3 - 2 * x * x + 1
    for x, b in ((2, -7), (-2 / 3, 67 / 27)):
        bliskie(pochodna(f, x), 4, 1e-5)
        bliskie(f(x), 4 * x + b)


@sprawdza("2015-maj#13")
def _():
    m = (12 + sq(109)) / 5
    _d, x = kw(m + 1, 2 * (m - 2), 4 - m)
    assert len(x) == 2 and abs(x[0] - x[1]) > 0.01
    bliskie(x[0] ** 2 - x[1] ** 2, x[0] ** 4 - x[1] ** 4)

    def g(m):
        _d, x = kw(m + 1, 2 * (m - 2), 4 - m)
        return x[0] ** 2 + x[1] ** 2 - 1

    takie_same(zera(g, 3.51, 30, 3000), [m])
    takie_same(zera(g, -0.99, -0.01, 3000), [])


@sprawdza("2015-maj#14")
def _():
    D, A, B, C, S = (0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 2)
    u = minus(B, S)
    t = il(minus(A, S), u) / il(u, u)
    E = tuple(S[i] + t * u[i] for i in range(3))
    v, w = minus(A, E), minus(C, E)
    c = il(v, w) / math.hypot(*v) / math.hypot(*w)
    bliskie(sq(1 - c * c), 2 * sq(6) / 5)


@sprawdza("2015-maj#15")
def _():
    for r, (a, b, c) in (((1, 4, 7), (-12, 39, -28)), ((-2, 1, 4), (-3, -6, 8)), ((-5, -2, 1), (6, 3, -10))):
        assert 1 + a + b + c == 0
        assert all(x**3 + a * x * x + b * x + c == 0 for x in r)


@sprawdza("2015-maj#16")
def _():
    r, v = minimum(lambda r: -pi * r * r * sq((10 - r) ** 2 - r * r) / 3, 0, 5)
    bliskie(r, 4, 1e-5)
    bliskie(-v, 32 * sq(5) * pi / 3)


# --- czerwiec 2015
@sprawdza("2015-czerwiec#1")
def _():
    assert 3 + 2 - 6 == -1


@sprawdza("2015-czerwiec#2")
def _():
    takie_same(zera(lambda x: math.log(x, 2) + x - 1, 0.001, 20), [1])


@sprawdza("2015-czerwiec#3")
def _():
    f = lambda x: x**3 / 3 + 2 * x
    assert all(f((i + 1) / 10) > f(i / 10) for i in range(-100, 100))


@sprawdza("2015-czerwiec#4")
def _():
    for a in (0.3, 2.0, 4.4):
        bliskie(math.sin(a) + math.sin(pi - a), 2 * math.sin(a))


@sprawdza("2015-czerwiec#5")
def _():
    for i in range(-800, 801):
        x = i / 100
        assert (x * (x * x - 9) >= -1e-9) == (-3 <= x <= 0 or x >= 3), x


@sprawdza("2015-czerwiec#6")
def _():
    assert max(x for x in range(-3000, 3000) if abs(x) < abs(x - 1025)) == 512


@sprawdza("2015-czerwiec#7")
def _():
    _x, v = minimum(lambda x: math.hypot(x - 1, 3 / 4 * x - 61 / 14 + 4), -10, 10)
    bliskie(v, 11 / 35)


@sprawdza("2015-czerwiec#8")
def _():
    a = math.log(2, 12)
    bliskie(math.log(64, 6), 6 * a / (1 - a))


@sprawdza("2015-czerwiec#9")
def _():
    A, C = (0, 0), (10, 0)
    a, c = math.radians(50), math.radians(60)
    AB = 10 * math.sin(c) / math.sin(a + c)
    B = (AB * math.cos(a), AB * math.sin(a))

    def punkt(P, Q, t):
        return (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))

    def srodek(P, Q, R):
        d = 2 * (P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1]))
        n = [il(X, X) for X in (P, Q, R)]
        return (
            (n[0] * (Q[1] - R[1]) + n[1] * (R[1] - P[1]) + n[2] * (P[1] - Q[1])) / d,
            (n[0] * (R[0] - Q[0]) + n[1] * (P[0] - R[0]) + n[2] * (Q[0] - P[0])) / d,
        )

    D, E, G = punkt(A, B, 0.55), punkt(A, C, 0.45), punkt(B, C, 0.5)
    o1, o2 = srodek(A, D, E), srodek(B, D, G)
    u = minus(o2, o1)
    t = il(minus(D, o1), u) / il(u, u)
    F = tuple(2 * (o1[i] + t * u[i]) - D[i] for i in range(2))
    O = srodek(C, E, G)
    bliskie(math.dist(O, F), math.dist(O, C), 1e-6)


@sprawdza("2015-czerwiec#10")
def _():
    f = lambda x: (4 * math.sin(x) ** 2 - 1) * math.sin(x) - math.cos(x) ** 2 + 3 * math.sin(x) ** 2
    pkt = [-5 * pi / 6, -pi / 2, -pi / 6]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    for i in range(1, 100000):
        x = -pi + i / 100000 * pi
        assert abs(f(x)) > 1e-7 or min(abs(x - p) for p in pkt) < 1e-3, x


@sprawdza("2015-czerwiec#11")
def _():
    C, A, B = (0, 0), (15, 0), (0, 20)
    D = tuple(A[i] + 10 / 25 * (B[i] - A[i]) for i in range(2))
    bliskie(math.dist((5, 5), D), 5)
    bliskie(math.dist(C, D), sq(145))


@sprawdza("2015-czerwiec#12")
def _():
    A, B, C = (1, 5), (0, 0), (9, 0)
    D = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    S = (D[0] / 2, D[1] / 2)
    P = A[0] + (S[0] - A[0]) * A[1] / (A[1] - S[1])
    bliskie(C[0] - P, 6)


@sprawdza("2015-czerwiec#13")
def _():
    assert sum(str(n).count("2") <= 2 for n in range(10000, 100000, 2)) == 44361


@sprawdza("2015-czerwiec#14")
def _():
    A, B = (-8, 0, 0), (8, 0, 0)
    C = (A[0] + 8 * sq(3) * sq(3) / 2, 8 * sq(3) / 2, 0)
    D = (-C[0], C[1], 0)
    S = (0, 0, 4)
    for P in (A, B, C, D):
        bliskie(math.dist(S, P), 4 * sq(5))
    u = minus(D, S)
    t = -il(S, u) / il(u, u)
    bliskie(math.hypot(*(S[i] + t * u[i] for i in range(3))), 8 * sq(5) / 5)


@sprawdza("2015-czerwiec#15")
def _():
    def war(m):
        if m == 5:
            return False
        a = (m * m + m - 6) / (m - 5)
        if a >= 0:
            return False
        _d, x = kw(a, -(m - 2), m - 5)
        return len(x or []) == 2 and abs(x[0] - x[1]) > 1e-9 and x[0] * x[1] > 0

    takie_same([m for m in range(-100, 101) if war(m)], [-4])


@sprawdza("2015-czerwiec#16")
def _():
    r, v = minimum(lambda r: -pi * r * r * sq((2 - r) ** 2 - r * r) / 3, 0, 1)
    bliskie(r, 0.8, 1e-5)
    bliskie(-v, 32 * sq(5) * pi / 375)
