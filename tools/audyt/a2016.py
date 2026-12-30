from audyt import *
from a2019 import kat
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
comb = math.comb


# --- maj 2016
@sprawdza("2016-maj#1")
def _():
    x, y = 1.0, 1.0
    wsp = 3 * 2 * sq(3) * 16
    bliskie(wsp, 96 * sq(3))
    for y in (0.5, 2):
        bliskie((2 * sq(3) + 4 * y) ** 3, (2 * sq(3)) ** 3 + 3 * 12 * 4 * y + wsp * y * y + 64 * y**3)


@sprawdza("2016-maj#2")
def _():
    assert 6 + 3 - 5 - 4 == 0


@sprawdza("2016-maj#3")
def _():
    f = lambda x: 2 + 3 / (x - 3)  # asymptoty x=3, y=2, f(0)=1
    bliskie(f(0), 1)
    for p, ile in ((0, 1), (2, 1), (3, 2), (1, 2)):
        rozw = {round(3 + 3 / (v - 2), 6) for v in (p, -p) if v != 2}
        assert len(rozw) == ile, p


@sprawdza("2016-maj#4")
def _():
    for x in (-3, 0.4, 5):
        bliskie(pochodna(lambda t: (3 * t - 1) / (t * t + 4), x), (-3 * x * x + 2 * x + 12) / (x * x + 4) ** 2, 1e-5)


@sprawdza("2016-maj#5")
def _():
    n = 1e6
    bliskie((-2 * n * n + 4 * n) ** 3 / (5 * n**6 - 4), -8 / 5, 1e-4)


@sprawdza("2016-maj#6")
def _():
    assert int(2260 / (2260 + 740) * 1000) == 753


@sprawdza("2016-maj#7")
def _():
    def war(x):
        q = 1 / (2 * x - 371)
        return 0 < q < 1

    assert min(x for x in range(-500, 500) if war(x)) == 187


@sprawdza("2016-maj#8")
def _():
    for i in range(1, 2000):
        t = i / 2000 * pi / 2
        assert sq(2) * (math.cos(t) + math.sin(t)) <= 2 + 1e-12


@sprawdza("2016-maj#9")
def _():
    a = zera(lambda a: a**3 - 2 * a * a + 2 * a - 2, 1, 3)[0]
    b = 1
    d = math.hypot(a, b)
    A, B, D = (0, 0), (a, 0), (0, b)
    r = (a + b - d) / 2
    DN = (a + d - b) / 2
    N = (a * DN / d, b - b * DN / d)
    bliskie(N[1], r)  # S=(r,r) leży na MN
    bliskie(N[0], b)


@sprawdza("2016-maj#10")
def _():
    def war(a):
        if abs(a + 1) < 1e-9:
            return False
        x = 7 / (a + 1)
        return x > 0 and x - 2 > 0

    siatka(war, lambda a: -1 < a < 2.5, -8, 8, pomin=(-1, 2.5))


@sprawdza("2016-maj#11")
def _():
    for i in range(0, 20001):
        x = i / 20000 * 2 * pi
        if min(abs(x - p) for p in (pi / 6, pi / 2, 3 * pi / 2, 11 * pi / 6)) < 1e-3:
            continue
        war = (2 * math.cos(x) - sq(3)) / math.cos(x) ** 2 < 0
        assert war == (pi / 6 < x < 11 * pi / 6), x


@sprawdza("2016-maj#12")
def _():
    def war(m):
        _d, x = kw(1, 2 * (m + 1), 6 * m + 1)
        if not x or len(x) < 2 or abs(x[0] - x[1]) < 1e-9:
            return False
        return x[0] * x[1] > 0 and abs(x[0] - x[1]) < 3

    siatka(war, lambda m: -1 / 6 < m < 0 or 4 < m < 4.5, -3, 8, pomin=(-1 / 6, 0, 4, 4.5))


@sprawdza("2016-maj#13")
def _():
    A, B, C, D = (30, 32), (0, 8), (8 / 3, 14 / 3), (6, 2)
    O = (49 / 3, 55 / 3)
    for P in (A, B, C, D):
        bliskie(math.dist(O, P), math.dist(O, A))
    bliskie(C[0] - C[1] + 2, 0)
    bliskie((B[0] + D[0]) / 2 - (B[1] + D[1]) / 2 + 2, 0)
    bliskie(il(minus(D, B), (1, 1)), 0)


@sprawdza("2016-maj#14")
def _():
    assert sum(p.count(1) == 3 for p in itertools.product((1, 2, 3), repeat=10)) == 15360


@sprawdza("2016-maj#15")
def _():
    A, B, C, S = (-5, -5, 0), (5, -5, 0), (5, 5, 0), (0, 0, 5)
    u = minus(B, S)
    t = il(minus(A, S), u) / il(u, u)
    E = tuple(S[i] + t * u[i] for i in range(3))
    v, w = minus(A, E), minus(C, E)
    bliskie(il(v, w) / math.hypot(*v) / math.hypot(*w), -0.5)
    bliskie(100 * 5 / 3, 500 / 3)


@sprawdza("2016-maj#16")
def _():
    y = lambda x: 2 - x * x / 2
    x, _v = minimum(lambda x: -pole_wielokata([(-2, 0), (2, 0), (x, y(x)), (-x, y(x))]), 0, 2)
    bliskie(x, 2 / 3, 1e-5)
    bliskie(y(2 / 3), 16 / 9)


# --- czerwiec 2016
@sprawdza("2016-czerwiec#1")
def _():
    f = lambda x: abs(3 + 5 ** (3 - x)) - 1
    assert 2 < f(15) < 2.000001 and f(-10) > 1e6 and all(f(x / 3) > 2 for x in range(-30, 60))


@sprawdza("2016-czerwiec#2")
def _():
    t = math.radians(75)
    bliskie(math.sin(t) ** 2 - math.cos(t) ** 2, sq(3) / 2)


@sprawdza("2016-czerwiec#3")
def _():
    A, B = (0, 0), (20, 0)
    # C: AC=10, BC=12
    x = (100 - 144 + 400) / 40
    C = (x, sq(100 - x * x))
    D = (C[0] - zera(lambda d: math.hypot(C[0] - d, C[1]) - 6, 0, C[0])[0], C[1])
    bliskie(math.dist(A, D), 6)
    bliskie(kat(B, A, C), kat(A, C, D), 1e-6)


@sprawdza("2016-czerwiec#4")
def _():
    bliskie(0.5 / (sq(3) / 2), sq(3) / 3)


@sprawdza("2016-czerwiec#5")
def _():
    n = 1e5
    assert abs((-7 * n**3 + 3 * n) / (1 + 2 * n + 3 * n * n + 4 * n**5)) < 1e-8


@sprawdza("2016-czerwiec#6")
def _():
    a = 12 / 13
    bliskie(sum(a * a**i for i in range(2000)), 12)
    assert int(a * 1000) == 923


@sprawdza("2016-czerwiec#7")
def _():
    assert int((3 / 5 - 2 / 7) * 1000) == 314


@sprawdza("2016-czerwiec#8")
def _():
    for _i in range(100000):
        a, b, c, d = (random.uniform(1e-3, 20) for _j in range(4))
        assert sq(a + b) * sq(c + d) >= sq(a * c) + sq(b * d) - 1e-9


@sprawdza("2016-czerwiec#9")
def _():
    for i in range(-600, 1001):
        x = i / 100
        assert (abs(x * x - 3 * x + 2) >= abs(x - 1) - 1e-12) == (x <= 1 or x >= 3), x


@sprawdza("2016-czerwiec#10")
def _():
    a = [10]
    for n in range(1, 10):
        a.append(a[-1] + n - 4)
    assert a[3] == 4 and any(a[i + 1] > a[i] for i in range(len(a) - 1))


@sprawdza("2016-czerwiec#11")
def _():
    B, H, A, C, K = (1, 0, 0), (0, 1, 1), (0, 0, 0), (1, 1, 0), (1, 0, 0.5)
    P = tuple(B[i] + 0.25 * (H[i] - B[i]) for i in range(3))
    det = lambda u, v, w: u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0])
    bliskie(det(minus(C, A), minus(K, A), minus(P, A)), 0)


@sprawdza("2016-czerwiec#12")
def _():
    wart = []
    for i in range(-3000, 3001):
        k = i / 1000
        if k == 0:
            continue
        _d, x = kw(k * k, k - 1, 1)
        if x and len(x) == 2 and abs(x[0] - x[1]) > 1e-9:
            wart.append(2 ** (1 / x[0] + 1 / x[1]))
    bliskie(min(wart), 4 ** (1 / 3), 3e-3)
    bliskie(max(wart), 4, 3e-3)
    assert all(abs(w - 2) > 1e-6 for w in wart)


@sprawdza("2016-czerwiec#13")
def _():
    for i in range(1, 20000):
        x = i / 20000 * 2 * pi
        if min(abs(x - 7 * pi / 6), abs(x - 11 * pi / 6)) < 1e-3:
            continue
        war = (2 * math.sin(x) - 3) * (2 * math.sin(x) + 1) > 0
        assert war == (7 * pi / 6 < x < 11 * pi / 6), x


@sprawdza("2016-czerwiec#14")
def _():
    a, b = (sq(7) + 1) / 4, (sq(7) - 1) / 4
    bliskie(a * a + b * b, 1)
    bliskie(a - b, 0.5)


@sprawdza("2016-czerwiec#15")
def _():
    assert sum(sum(int(c) % 2 for c in str(n)) == 3 for n in range(10000, 100000)) == 28750


@sprawdza("2016-czerwiec#16")
def _():
    A, B, C = (-7, -2), (4, -7), (6, 12)
    bliskie(math.dist(A, C), math.dist(B, C))
    u = minus(C, B)
    bliskie(il(u, (19, -2)), 0)
    bliskie(2 * A[0] + 19 * A[1] + 52, 0)


@sprawdza("2016-czerwiec#17")
def _():
    r, v = minimum(lambda r: -pi * r * r * (1 - r * r) / r, 0.01, 1)
    bliskie(r, sq(3) / 3, 1e-5)
    bliskie(-v, 2 * sq(3) * pi / 9)
