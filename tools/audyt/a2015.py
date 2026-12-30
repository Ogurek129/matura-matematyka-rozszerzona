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


# --- próbna grudzień 2014
@sprawdza("probna-2014-grudzien#1")
def _():
    takie_same([b for b in range(-9, 10) if 2 * (-1) ** 3 - b - 1 == 0], [-3])


@sprawdza("probna-2014-grudzien#2")
def _():
    d = [2, 2, 0, 4 / sq(2)]  # odległości (-2,2) od x=0, y=0, y=-x, y=x
    assert [x < 2 for x in d] == [False, False, True, False]


@sprawdza("probna-2014-grudzien#3")
def _():
    f = lambda x: x**5 + 5 * x - 1
    assert all(f((i + 1) / 10) > f(i / 10) for i in range(-50, 50))


@sprawdza("probna-2014-grudzien#4")
def _():
    s, c, t = math.sin, math.cos, math.tan
    x = [pi / 2 + (i / 1000) * pi / 4 for i in range(1, 1000)]
    w = [all(t(v) > s(v) for v in x), all(c(v) > s(v) for v in x), all(c(v) > t(v) for v in x), all(t(v) > c(v) for v in x)]
    assert w == [False, False, True, False]


@sprawdza("probna-2014-grudzien#5")
def _():
    takie_same(zera(lambda x: 3 ** (x - 2) - 0.3, -20, 20), [2 + math.log(0.3, 3)])


@sprawdza("probna-2014-grudzien#6")
def _():
    b = -2 + sq(11)
    a = b + 4
    bliskie(a * b, 7)
    bliskie(a**3 * b + a * b**3, 210)


@sprawdza("probna-2014-grudzien#7")
def _():
    bliskie(math.sin(2 * math.atan(3 / 5)), 15 / 17)


@sprawdza("probna-2014-grudzien#8")
def _():
    n = 10**7
    bliskie(n**2 / (n + 2) - (n + 2) ** 2 / (n + 444), 438, 0.05)


@sprawdza("probna-2014-grudzien#9")
def _():
    bliskie(pochodna(lambda x: x * x / (x - 4), 12), 0.75, 1e-5)


@sprawdza("probna-2014-grudzien#10")
def _():
    takie_same(zera(lambda x: 4 * x**3 - 4, -5, 5), [1])
    assert 4 * 1 - 3 == 1


@sprawdza("probna-2014-grudzien#11")
def _():
    pkt = {k * pi / 2 for k in range(0, 5)} | {pi / 6 + k * pi / 3 for k in range(6)}
    f = lambda x: math.sin(5 * x) - math.sin(x)
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    for i in range(0, 200000):
        x = i / 200000 * 2 * pi
        assert abs(f(x)) > 1e-6 or min(abs(x - p) for p in pkt | {2 * pi}) < 1e-3, x


@sprawdza("probna-2014-grudzien#12")
def _():
    bliskie(sum(pi / 4**n for n in range(1, 60)), pi / 3)


@sprawdza("probna-2014-grudzien#13")
def _():
    f = lambda a: a / (2 + a**3)
    assert all(f(1 + (i + 1) / 100) < f(1 + i / 100) for i in range(2000))


@sprawdza("probna-2014-grudzien#14")
def _():
    for _i in range(5000):
        a, b = random.uniform(0.01, 3.1), random.uniform(0.01, 3.1)
        g = pi - a - b
        if g > 0 and math.sin(a) ** 2 + math.sin(b) ** 2 < math.sin(g) ** 2 - 1e-12:
            assert math.cos(g) < 0


@sprawdza("probna-2014-grudzien#15")
def _():
    A, B, E = (0, 0), (10, 0), (10, 3)
    fx = 10 - 3 * 3 / 10  # F=(fx,6), EF prostopadłe do AE
    F = (fx, 6)
    bliskie(il(minus(A, E), minus(F, E)), 0)
    bliskie(kat(A, B, E), kat(A, E, F))


@sprawdza("probna-2014-grudzien#16")
def _():
    r = list(itertools.product(range(1, 7), repeat=3))
    B = [x for x in r if 6 in x]
    bliskie(sum(1 in x for x in B) / len(B), 30 / 91)


@sprawdza("probna-2014-grudzien#17")
def _():
    for r in (1, 9):
        bliskie(math.dist((r, r), (3, 1)), r + 1)
    takie_same(zera(lambda r: math.dist((r, r), (3, 1)) - r - 1, 0.01, 50), [1, 9])


@sprawdza("probna-2014-grudzien#18")
def _():
    x, v = minimum(lambda x: -(4 + x) * sq(16 - x * x), 0, 4)
    bliskie(x, 2, 1e-5)
    bliskie(-v, 12 * sq(3))


# --- przykładowy arkusz CKE 2015
P = "2015-przykladowy-arkusz-cke#"


@sprawdza(P + "1")
def _():
    s = sum((1 / 5 if k <= 2 else 3 / 5) / 6 for k in range(1, 7))
    bliskie(s, 7 / 15)


@sprawdza(P + "2")
def _():
    bliskie(sum(3 / sq(2) ** n for n in range(1, 120)), 3 / (sq(2) - 1))


@sprawdza(P + "3")
def _():
    bliskie(665 * 3 - 92 / 3 + 152 / 3, 2015)


@sprawdza(P + "4")
def _():
    assert math.dist((0, 1), (1, 0)) < 5 - 3


@sprawdza(P + "5")
def _():
    for a in (0.3, 1.7, 4.0):
        bliskie(math.sin(a) + math.sin(3 * a), 2 * math.sin(2 * a) * math.cos(a))


@sprawdza(P + "6")
def _():
    assert min(x for x in range(-1000, 1000) if 2 * abs(x + 57) == abs(x - 39)) == -153


@sprawdza(P + "7")
def _():
    n = 10**8
    bliskie((3 * n * n - 5 * n + 2) / ((8 * n + 7) * (n + 4)), 0.375, 1e-6)


@sprawdza(P + "8")
def _():
    bliskie(pochodna(lambda x: (x - 8) / (x * x + 6), 0.5), 0.352, 1e-6)


@sprawdza(P + "9")
def _():
    bliskie(math.log(27**0.25, 3) - math.log(math.log(3 ** (1 / 9), 3), 3), 2.75)


@sprawdza(P + "10")
def _():
    O = lambda k: (math.sin(2 * pi * k / 24), math.cos(2 * pi * k / 24))
    P11, P22, P1, P16 = O(11), O(22), O(1), O(16)
    u, v = minus(P22, P11), minus(P16, P1)
    w = minus(P1, P11)
    t = (w[0] * v[1] - w[1] * v[0]) / (u[0] * v[1] - u[1] * v[0])
    A = (P11[0] + t * u[0], P11[1] + t * u[1])
    bliskie(kat(A, P16, P11), 60)


@sprawdza(P + "11")
def _():
    for _i in range(20000):
        x, m = random.uniform(-9, 9), random.uniform(-9, 9)
        assert 20 * x * x - 24 * m * x + 18 * m * m >= 4 * x + 12 * m - 5 - 1e-9


@sprawdza(P + "12")
def _():
    p = [comb(6, k) / 64 for k in range(7)]
    bliskie((p[3] + p[5]) / sum(p[2:]), 26 / 57)


@sprawdza(P + "13")
def _():
    siatka(lambda m: abs(2 * m + 3) / sq(m * m + 1) < 3, lambda m: m < 0 or m > 2.4, -10, 10, [0, 2.4], 2000)


@sprawdza(P + "14")
def _():
    bliskie(pochodna(lambda x: x * x + 1, 3), 6, 1e-5)
    assert 6 * 3 - 8 == 10


@sprawdza(P + "15")
def _():
    a, al = 2.0, 1.2
    S = (0, 0, a * sq(math.tan(al) ** 2 - 1) / 2)
    A, B = (-1, -1, 0), (1, -1, 0)
    u, v = minus(S, A), minus(B, A)
    bliskie(math.acos(il(u, v) / math.hypot(*u) / math.hypot(*v)), al)
    bliskie(a * a * S[2] / 3, a**3 * sq(math.tan(al) ** 2 - 1) / 6)


@sprawdza(P + "16")
def _():
    A, B, C = (0, 0), (60, 0), (10, 22)
    M, L = (20, 0), (2.5, 5.5)
    u, v = minus(L, B), minus(M, C)
    w = minus(C, B)
    t = (w[0] * v[1] - w[1] * v[0]) / (u[0] * v[1] - u[1] * v[0])
    S = (B[0] + t * u[0], B[1] + t * u[1])
    for trojkat, pole in (((A, B, C), 660), ((A, M, S), 40), ((A, L, S), 45), ((B, M, S), 80), ((C, L, S), 135)):
        bliskie(pole_wielokata(list(trojkat)), pole)


@sprawdza(P + "17")
def _():
    # rozmieszczenia czterech "jedności" na 100 cyfrach, co najmniej jedna na pierwszej
    s = sum(1 for c in itertools.combinations_with_replacement(range(100), 4) if 0 in c)
    assert s == 171700


@sprawdza(P + "18")
def _():
    x, v = minimum(lambda x: -x * (80 - 2 * x) * (50 - 2 * x), 0, 25)
    bliskie(x, 10, 1e-5)
    bliskie(-v, 18000)
