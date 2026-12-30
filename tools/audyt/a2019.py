from audyt import *
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
comb = math.comb


def kat(P, X, Y):
    u, v = minus(X, P), minus(Y, P)
    return math.degrees(math.acos(il(u, v) / math.hypot(*u) / math.hypot(*v)))


# --- maj 2019
@sprawdza("2019-maj#1")
def _():
    for x, y in ((2, 7), (0.3, 5)):
        bliskie(math.log(y, 1 / x) * math.log(x, 1 / y), 1)


@sprawdza("2019-maj#2")
def _():
    t = math.radians(105)
    bliskie(math.cos(t) ** 2 - math.sin(t) ** 2, -sq(3) / 2)


@sprawdza("2019-maj#3")
def _():
    f = lambda x: abs(abs(x - 1) - 2)
    for x, y in ((-1, 0), (1, 2), (3, 0), (-4, 3), (6, 3)):
        assert f(x) == y


@sprawdza("2019-maj#4")
def _():
    bliskie((1 - 1 / 4) / 5, 3 / 20)


@sprawdza("2019-maj#5")
def _():
    n = 1e8
    g = (9 * n**3 + 11 * n * n) / (7 * n**3 + 5 * n * n + 3 * n + 1) - n * n / (3 * n * n + 1)
    assert int(g * 1000) == 952


@sprawdza("2019-maj#6")
def _():
    assert sum(int("".join(p)) for p in itertools.permutations("13579")) == 6666600


@sprawdza("2019-maj#7")
def _():
    f = lambda x: 2 * x * x + x + 2219
    assert f(10) == 2429
    bliskie(f(10) - 10 * pochodna(f, 10), 2019, 1e-4)


@sprawdza("2019-maj#8")
def _():
    for _i in range(100000):
        x = random.uniform(1e-3, 50)
        y, a = x + random.uniform(1e-3, 50), random.uniform(1e-3, 50)
        assert (x + a) / (y + a) + y / x > 2


@sprawdza("2019-maj#9")
def _():
    A, B, C = (0, 0), (10, 0), (5, 7)
    for t in (0.1, 0.5, 0.93):
        M = (C[0] * t, C[1] * t)
        N = (C[0] + (B[0] - C[0]) * t, C[1] - C[1] * t)
        bliskie(abs(N[0] - M[0]), 5)


@sprawdza("2019-maj#10")
def _():
    A, D, B = (0, 0), (6, 0), (55, 0)
    # C: AC=16, CD=14
    x = (16**2 - 14**2 + 36) / 12
    C = (x, sq(256 - x * x))
    bliskie(math.dist(C, D), 14)
    bliskie(math.dist(B, C), math.dist(B, D))
    bliskie(16 + math.dist(A, B) + math.dist(B, C), 120)


@sprawdza("2019-maj#11")
def _():
    for a in (6 - 6 * sq(3), 6, 6 + 6 * sq(3)):
        d = math.dist((6, 4), (a, -2))
        assert abs(d - 12) < 1e-9 or abs(d - 6) < 1e-9
    bliskie(6**2 + 4**2 - 43, 9)


@sprawdza("2019-maj#12")
def _():
    a, b, c = 1, 2, 3
    g = (1 / a, 2 / (3 * b), 1 / (2 * a + 2 * b + c))
    bliskie(g[1] / g[0], 1 / 3)
    bliskie(g[2] / g[1], 1 / 3)


@sprawdza("2019-maj#13")
def _():
    W = lambda x: 2 * x**3 + 3 * x * x - 11 * x - 6
    assert W(2) == 0 and W(-1) == 6
    for i in range(-600, 601):
        x = i / 100
        assert (W(x) <= 1e-9) == (x <= -3 or -0.5 <= x <= 2), x


@sprawdza("2019-maj#14")
def _():
    f = lambda x: math.cos(x) * (math.sin(x - pi / 3) + math.sin(x + pi / 3)) - math.sin(x) / 2
    trig(f, 0.5, 6.5, [pi / 3 + 0, pi, 5 * pi / 3, 2 * pi])


@sprawdza("2019-maj#15")
def _():
    P = lambda a: sq(3) / 2 * a * a + 3 * a * 2 / (sq(3) / 4 * a * a)
    a, v = minimum(P, 0.3, 10)
    bliskie(a, 2, 1e-5)
    bliskie(v, 6 * sq(3))


# --- czerwiec 2019
@sprawdza("2019-czerwiec#1")
def _():
    takie_same([m for m in range(-10, 11) if 4 - m * m == 0 and m * m - 3 * m + 2 == 0], [2])


@sprawdza("2019-czerwiec#2")
def _():
    A, B, C = (1, 1), (6, 3), (4, 5)
    D = {(P[0] + Q[0] - R[0], P[1] + Q[1] - R[1]) for P, Q, R in ((A, B, C), (B, C, A), (C, A, B))}
    assert len(D) == 3


@sprawdza("2019-czerwiec#3")
def _():
    from fractions import Fraction as F

    W = lambda x: 15 * x**5 - 133 * x**4 + 383 * x**3 - 499 * x**2 + 146 * x + 120
    assert [W(x) == 0 for x in (F(6, 5), F(7, 6), F(8, 7), F(9, 5))] == [True, False, False, False]


@sprawdza("2019-czerwiec#4")
def _():
    bliskie(sum(0.6 * (2 / 3) ** i for i in range(200)), 9 / 5)


@sprawdza("2019-czerwiec#5")
def _():
    par = list(itertools.permutations([1] * 10 + [0] * 6, 2))
    bliskie(sum(a and b for a, b in par) / len(par), 0.375)


@sprawdza("2019-czerwiec#6")
def _():
    assert sum(math.prod(p) == 28 for p in itertools.product((1, 2, 4, 7), repeat=7)) == 147


@sprawdza("2019-czerwiec#7")
def _():
    bliskie(pochodna(lambda x: (25 * x * x - 9) / (x * x + 2), 10), 295 / 2601, 1e-5)


@sprawdza("2019-czerwiec#8")
def _():
    A, B, C, D = (0, 0), (5, -1), (9, 0), (6, 5)

    def dwu(P, X, Y):
        u, v = minus(X, P), minus(Y, P)
        return (u[0] / math.hypot(*u) + v[0] / math.hypot(*v), u[1] / math.hypot(*u) + v[1] / math.hypot(*v))

    u, v = dwu(A, B, D), dwu(C, B, D)
    t = ((C[0] - A[0]) * v[1] - (C[1] - A[1]) * v[0]) / (u[0] * v[1] - u[1] * v[0])
    E = (A[0] + t * u[0], A[1] + t * u[1])
    assert E[1] > 0 > B[1]
    bliskie(kat(B, A, C) - kat(D, A, C) + 2 * kat(E, A, C), 360, 1e-6)


@sprawdza("2019-czerwiec#9")
def _():
    for n in range(-999, 1000, 2):
        assert (n**5 - 3 * n**4 - n + 19) % 16 == 0


@sprawdza("2019-czerwiec#10")
def _():
    takie_same([n for n in range(3, 1000) if abs((180 - 360 / (n + 2)) - (180 - 360 / n) - 2) < 1e-9], [18])


@sprawdza("2019-czerwiec#11")
def _():
    A, B, C = (0, 0, 0), (6, 0, 0), (3, 3 * sq(3), 0)
    S = (3, sq(3), 2 * sq(6))
    D = tuple(S[i] + 2 / 3 * (B[i] - S[i]) for i in range(3))
    E = tuple(S[i] + 2 / 3 * (C[i] - S[i]) for i in range(3))
    bliskie(math.dist(D, E), 4)

    def normalna(P, Q, R):
        u, v = minus(Q, P), minus(R, P)
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

    bliskie(il(normalna(A, D, E), normalna(B, C, S)), 0)
    bliskie(9 * sq(3) * S[2] / 3, 18 * sq(2))


@sprawdza("2019-czerwiec#12")
def _():
    def war(m):
        _d, x = kw(4, 2 - 4 * m, m * m - m - 2)
        return bool(x) and len(x) == 2 and min(x) > 0 and x[0] ** 2 + x[1] ** 2 <= 17 / 4 + 1e-12

    siatka(war, lambda m: 2 < m <= 3, -5, 8, pomin=(2, 3))


@sprawdza("2019-czerwiec#13")
def _():
    A = (-2, 6)
    O = (4, 3)
    C = (10, 0)
    B = (O[0] + 3, O[1] + 6)
    D = (O[0] - 3, O[1] - 6)
    for P in (B, D):
        assert 2 * P[0] - P[1] - 5 == 0
    bliskie(pole_wielokata([A, B, C, D]), 90)
    bliskie(math.dist(A, B), 3 * sq(10))


@sprawdza("2019-czerwiec#14")
def _():
    f = lambda x: 4 * math.sin(7 * x) * math.cos(2 * x) - 2 * math.sin(9 * x) + 1
    trig(f, 0.001, pi - 0.001, [7 * pi / 30, 11 * pi / 30, 19 * pi / 30, 23 * pi / 30])


@sprawdza("2019-czerwiec#15")
def _():
    def P(x):
        a, b, c = 18 - x, 18 - 2 * x, 3 * x
        p = (a + b + c) / 2
        return sq(p * (p - a) * (p - b) * (p - c))

    x, v = minimum(lambda x: -P(x), 0.01, 5.99)
    bliskie(x, 4, 1e-5)
    bliskie(-v, 24 * sq(6))
