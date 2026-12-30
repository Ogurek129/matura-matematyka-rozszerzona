from audyt import *
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
comb = math.comb


def trig(f, a, b, punkty):
    """Miejsca zerowe f na [a, b] to dokładnie podane punkty."""
    for p in punkty:
        bliskie(f(p), 0, 1e-8)
    takie_same(zera(f, a - 0.0007, b + 0.0007), punkty)


# --- czerwiec 2022
@sprawdza("2022-czerwiec#1")
def _():
    bliskie(math.log(40, 18), (3 * math.log(2, 5) + 1) / (2 * math.log(3, 5) + math.log(2, 5)))


@sprawdza("2022-czerwiec#2")
def _():
    x = -3 + 1e-7
    bliskie((0.5 * x * x + 3.5 * x + 6) / (-x * x + 2 * x + 15), 1 / 16, 1e-6)


@sprawdza("2022-czerwiec#3")
def _():
    m, n = 3, -9
    bliskie(2 + 2 * m + n + 1, 0)
    bliskie(2 / 3 * n + 1 + m + 2, 0)


@sprawdza("2022-czerwiec#4")
def _():
    B = (5 * 4 / 5, 5 * 3 / 5)
    bliskie(pole_wielokata([(0, 0), (8, 0), B]), 12)
    bliskie(math.dist((8, 0), B), 5)


@sprawdza("2022-czerwiec#5")
def _():
    assert int(43 / 240 * 1000) == 179


@sprawdza("2022-czerwiec#6")
def _():
    for _i in range(100000):
        x, y = random.uniform(-9, 9), random.uniform(-9, 9)
        assert x**4 + y**4 > x * y * (x * x + y * y)


@sprawdza("2022-czerwiec#7")
def _():
    assert sum(sum(int(c) % 2 for c in str(n)) == 2 for n in range(10000, 100000)) == 27500


@sprawdza("2022-czerwiec#8")
def _():
    for i in range(-5000, 5001):
        x = i / 1000
        if x in (-0.5, -1.5):
            continue
        assert ((3 * x + 1) / (2 * x + 1) <= (3 * x + 4) / (2 * x + 3)) == (x < -1.5 or x > -0.5), x


@sprawdza("2022-czerwiec#9")
def _():
    A, B, C, D = (0, 0), (10, 0), (7, 4), (2, 4)
    k = 10 / 15
    O = (k * C[0], k * C[1])
    for kier, wynik in ((minus(C, B), "B'"), (minus(D, A), "A'")):
        x = O[0] - kier[0] * O[1] / kier[1]
        if wynik == "B'":
            b1 = x
        else:
            a1 = x
    bliskie(a1 - A[0], B[0] - b1)


@sprawdza("2022-czerwiec#10")
def _():
    q = (1 - sq(5)) / 2
    N = sum(q**i for i in range(1, 400, 2))
    P = sum(q**i for i in range(2, 401, 2))
    bliskie(N / P, N - P)


@sprawdza("2022-czerwiec#11")
def _():
    trig(lambda x: math.cos(3 * x) + sq(3) * math.sin(3 * x) + 1, 0, pi, [pi / 3, 5 * pi / 9, pi])


@sprawdza("2022-czerwiec#12")
def _():
    R = 1.7
    for al in (0.3, 0.9, 1.3):
        A, B = (-R, 0), (R, 0)
        C, D = (R * math.sin(al), R * math.cos(al)), (-R * math.sin(al), R * math.cos(al))
        V = pole_wielokata([A, B, C, D]) * math.dist(B, C) * math.tan(al)
        bliskie(V, 2 * R**3 * math.sin(al) * (1 + math.sin(al)) * math.sin(pi / 4 - al / 2))


@sprawdza("2022-czerwiec#13")
def _():
    def war(m):
        _d, x = kw(1, m - 3, m * m - m - 6)
        if not x or len(x) < 2:
            return False
        r = [4, *x]
        return len({round(v, 7) for v in r}) == 3 and r[0] * r[1] * r[2] > sum(v * v for v in r) - 5 * m - 51

    zly = (-3 - sq(17)) / 2
    siatka(war, lambda m: (-11 / 3 < m < -2 or 1 < m < 3) and abs(m - zly) > 1e-6, -6, 6, pomin=(-11 / 3, -2, 1, 3, zly))


@sprawdza("2022-czerwiec#14")
def _():
    S = (-3, 1)
    for x in zera(lambda x: (x - 6) ** 2 + (-3 * x - 10) ** 2 - 98, -10, 10):
        bliskie(math.dist((x, -3 * x - 6), S), sq(20), 1e-6)
    assert (3 * S[0] + S[1] + 6) * (3 * 6 + 4 + 6) < 0


@sprawdza("2022-czerwiec#15")
def _():
    x, v = minimum(lambda x: -(x + 1) * sq(1 - x * x), 0, 1)
    bliskie(x, 0.5, 1e-5)
    bliskie(-v, 3 * sq(3) / 4)


# --- maj 2021
@sprawdza("2021-maj#1")
def _():
    t = math.radians(165)
    bliskie(math.cos(t) ** 2 - math.sin(t) ** 2, sq(3) / 2)


@sprawdza("2021-maj#2")
def _():
    f = lambda x: (abs(math.cos(x)) - 2) / (math.cos(x) - 2)
    bliskie(f(0.7), 1)
    bliskie(f(pi), 1 / 3)


@sprawdza("2021-maj#3")
def _():
    for x in (-2, 0.5, 3):
        bliskie(x**4 + 81, (x * x - 3 * sq(2) * x + 9) * (x * x + 3 * sq(2) * x + 9))


@sprawdza("2021-maj#4")
def _():
    takie_same(zera(lambda x: 3 * x + abs(x - 4), -50, 50), [-2])


@sprawdza("2021-maj#5")
def _():
    n = 1e8
    bliskie(((3 * n + 2) ** 2 - (1 - 2 * n) ** 2) / (2 * n - 1) ** 2, 1.25, 1e-6)


@sprawdza("2021-maj#6")
def _():
    bliskie(math.log(4, 3), 4 / (math.log(18, 2) - 1))


@sprawdza("2021-maj#7")
def _():
    for i in range(-20000, 20001):
        x = i / 4000
        if x in (0, 1) or min(abs(x + 0.25), abs(x - 2 / 3)) < 1e-3:
            continue
        assert ((2 * x - 1) / (1 - x) <= (2 + 2 * x) / (5 * x)) == (x < -0.25 or 0 < x < 2 / 3 or x > 1), x


@sprawdza("2021-maj#8")
def _():
    A, B, C = (0, 0), (3, 0), (1.5, 1.5 * sq(3))
    D, E = (2, 0), (C[0] / 3, C[1] / 3)
    t = zera(lambda t: (E[0] - B[0]) * (D[1] + t * (C[1] - D[1]) - B[1]) - (E[1] - B[1]) * (D[0] + t * (C[0] - D[0]) - B[0]), 0, 1)[0]
    P = (D[0] + t * (C[0] - D[0]), D[1] + t * (C[1] - D[1]))
    bliskie(pole_wielokata([A, B, C]) / pole_wielokata([D, B, P]), 21, 1e-6)


@sprawdza("2021-maj#9")
def _():
    m = [n for n in range(1000, 10000) if n % 18 == 0]
    bliskie(sum(n % 15 == 0 for n in m) / len(m), 0.2)


@sprawdza("2021-maj#10")
def _():
    T, A, B = (7, 1), (8, -6), (5, 15)
    u = minus(B, A)
    bliskie(il(T, u), 0)
    bliskie(il(minus(T, A), (u[1], -u[0])), 0)
    bliskie(math.hypot(*T), 5 * sq(2))


@sprawdza("2021-maj#11")
def _():
    def war(m):
        _d, x = kw(4, -2 * (m + 1), m)
        return bool(x) and len(x) == 2 and abs(x[0] - x[1]) > 1e-9 and min(map(abs, x)) > 1e-9 and x[0] + x[1] <= 1 / x[0] + 1 / x[1] + 1e-12

    siatka(war, lambda m: m <= -1 or 0 < m < 1 or 1 < m <= 4, -8, 9, pomin=(-1, 0, 1, 4))


@sprawdza("2021-maj#12")
def _():
    trig(lambda x: math.cos(2 * x) - sq(2) / 2 * (math.cos(x) - math.sin(x)), 0, pi, [pi / 4, 7 * pi / 12])


@sprawdza("2021-maj#13")
def _():
    a, b, c = 4, 3, 5
    bliskie(a * b / (a + b + c), c / 5)


@sprawdza("2021-maj#14")
def _():
    def ostry(m):
        P = [(0, 2), (1, 3), (m, m * m)]
        return pole_wielokata(P) > 1e-9 and all(il(minus(P[i - 1], P[i]), minus(P[i - 2], P[i])) > 0 for i in range(3))

    l, p = (-1 - sq(17)) / 2, (-1 + sq(17)) / 2
    siatka(ostry, lambda m: l < m < -2 or 1 < m < p, -6, 6, pomin=(l, -2, 1, p))
    for m in (-3, 0.5, 4):
        bliskie(pole_wielokata([(0, 2), (1, 3), (m, m * m)]), abs(m * m - m - 2) / 2)


@sprawdza("2021-maj#15")
def _():
    a, v = minimum(lambda a: 100 * a * a + 300 * a * 144 / a**2, 4, 9)
    bliskie(a, 6, 1e-5)
    bliskie(v, 10800)


# --- czerwiec 2021
@sprawdza("2021-czerwiec#1")
def _():
    bliskie(((sq(3) - 1) ** 2 - (sq(3) + 1) ** 2) ** 3, -192 * sq(3))


@sprawdza("2021-czerwiec#2")
def _():
    n = 1e9
    for b in (1, -1):
        bliskie((b * n + 4) / (n + 1), (n + 1) / (b * n + 4), 1e-6)


@sprawdza("2021-czerwiec#3")
def _():
    takie_same(zera(lambda m: math.hypot(m - 2, m + 2) - math.hypot(m**1.5, 2**1.5), 0.0001, 20), [2])
    bliskie(math.hypot(-2, 2), 2**1.5)


@sprawdza("2021-czerwiec#4")
def _():
    f = lambda x: 2 * pi * math.sin(x / 2)
    bliskie(f(pi), 2 * pi)
    bliskie(f(3 * pi), -2 * pi)


@sprawdza("2021-czerwiec#5")
def _():
    for x in (-1, 0, 3, 7):
        assert 5 * x**3 - 7 * x * x - 4 * x - 4 == (x - 2) * (5 * x * x + 3 * x + 2)


@sprawdza("2021-czerwiec#6")
def _():
    c = math.log(9, 2)
    bliskie(math.log(54, 3), (3 * c + 2) / c)


@sprawdza("2021-czerwiec#7")
def _():
    A, B, C = (0, 0), (7, 0), (4.5, 3)
    D, E, F = (2, 0), (4, 0), (6, 0)
    G = (C[0] / 2, C[1] / 2)
    H = (B[0] + (C[0] - B[0]) / 3, C[1] / 3)
    u = minus(C, E)
    for P, Q in ((D, G), (F, H)):
        v = minus(Q, P)
        bliskie(u[0] * v[1] - u[1] * v[0], 0)
    bliskie(pole_wielokata([A, D, G]), 3 * pole_wielokata([F, B, H]))


@sprawdza("2021-czerwiec#8")
def _():
    trig(lambda x: 2 * math.cos(x) ** 2 - math.cos(x) - math.sin(2 * x) + math.sin(x), 0, 2 * pi, [pi / 4, pi / 3, 5 * pi / 4, 5 * pi / 3])


@sprawdza("2021-czerwiec#9")
def _():
    for t in (0.4, -2):
        bliskie(abs(t - 2 * (t + 4)) / sq(5), 2 * abs(2 * t + t + 4 - 1) / sq(5))


@sprawdza("2021-czerwiec#10")
def _():
    C, F, S = (2, 2, 0), (2, 0, 2), (0, 2, 1)
    katy = []
    for X, Y, Z in ((C, F, S), (F, C, S), (S, C, F)):
        u, v = minus(Y, X), minus(Z, X)
        katy.append(math.degrees(math.acos(il(u, v) / math.hypot(*u) / math.hypot(*v))))
    bliskie(min(katy), 45)


@sprawdza("2021-czerwiec#11")
def _():
    p = sum(max(s) - min(s) == 2 for s in itertools.combinations(range(10), 3)) / comb(10, 3)
    bliskie(p, 1 / 15)


@sprawdza("2021-czerwiec#12")
def _():
    def ile(m):
        _d, x = kw(1, m - 1, -6 * m * m + 2 * m)
        if not x and abs(_d) < 1e-9:
            x = [(1 - m) / 2]
        return len({round(v, 5) for v in [3, *x]})

    for m in (-2 / 3, 0.2, 1.5):
        assert ile(m) == 2, m
    for i in range(-500, 501):
        m = i / 100
        if min(abs(m + 2 / 3), abs(m - 0.2), abs(m - 1.5)) > 0.01:
            assert ile(m) == 3, m


@sprawdza("2021-czerwiec#13")
def _():
    k, x = -4 / 27, -2 / 3
    f = lambda x: (x**3 + k) / x
    bliskie(f(x), -x)
    bliskie(pochodna(f, x), -1)


@sprawdza("2021-czerwiec#14")
def _():
    BC = sq(14) - 2
    AB, AD, CD, BD = 4, 8, BC + 4, 6
    bliskie((AD * AD + BD * BD - AB * AB) / (2 * AD * BD), 7 / 8)
    bliskie(BC * BC + CD * CD, BD * BD)
    bliskie(AB + CD, BC + AD)


@sprawdza("2021-czerwiec#15")
def _():
    x, v = minimum(lambda x: -x * (4 - 2 * x) / (4 - x), 0, 2)
    bliskie(x, 4 - 2 * sq(2), 1e-5)
    bliskie(-v, 12 - 8 * sq(2))
    a = 4 - 2 * sq(2)
    bliskie(2 * a + sq(2) * a, 4)
