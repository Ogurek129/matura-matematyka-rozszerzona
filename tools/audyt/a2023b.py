from audyt import *
from a2023 import il, minus
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt
g = lambda x: abs(-x * x / 4 + 3 * x - 5)


# --- próbna grudzień 2022
@sprawdza("probna-2022-grudzien#1")
def _():
    bliskie(math.log(5, 3) * math.log(27, 25) / math.log(49 ** (1 / 6), 7), 4.5)


@sprawdza("probna-2022-grudzien#2.1")
def _():
    w = [g(9 + i / 10000) for i in range(20001)]
    bliskie(max(w), 9 / 4)
    bliskie(min(w), 0)


@sprawdza("probna-2022-grudzien#2.2")
def _():
    for i in range(-600, 601):
        m = i / 100
        if abs(abs(m) - 4) < 0.02 or abs(abs(m) - 5) < 0.02 or 0 < abs(m) < 0.02:
            continue
        c = abs(m)
        ile = len(zera(lambda x: g(x) - c, 1e-9, 40, 4000)) if c else len([x for x in (2, 10) if g(x) == 0])
        assert (ile == 2) == (c == 0 or 4 < c < 5), (m, ile)


@sprawdza("probna-2022-grudzien#3")
def _():
    for _i in range(100000):
        x = random.uniform(-20, 20)
        y = random.uniform(1 - x, 1 - x + 20)
        assert x**3 + 2 * x * y + y**3 >= x * x + x * y * (x + y) + y * y - 1e-6


@sprawdza("probna-2022-grudzien#4")
def _():
    assert round(sum(math.comb(20, k) * 0.1**k * 0.9 ** (20 - k) for k in (0, 1, 2)), 2) == 0.68


@sprawdza("probna-2022-grudzien#5")
def _():
    f = lambda x: 6 * math.sin(x) + 2 * sq(3) * math.cos(x) + 3 * math.tan(x) + sq(3)
    pkt = [2 * pi / 3, 5 * pi / 6, 4 * pi / 3, 11 * pi / 6]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    z = [x for x in zera(f, 0, 2 * pi) if abs(f(x)) < 1]
    takie_same(z, pkt)


@sprawdza("probna-2022-grudzien#6")
def _():
    for A, B in ((60, 60), (50, 70)):
        C = 180 - A - B
        warunki = (90 + C / 2) + C == 180 and (90 + B / 2) + B == 180
        assert warunki == (A == 60 and B == 60)


@sprawdza("probna-2022-grudzien#7")
def _():
    x, v = minimum(lambda x: (22 * x * x - 621.5 * x + 23430) / (480 + x), 0, 50)
    bliskie(x, 15, 1e-5)
    bliskie(v, 38.5)


@sprawdza("probna-2022-grudzien#8")
def _():
    for i in range(-10000, 10001):
        x = i / 1000
        if abs(x) == 2:
            continue
        dobre = (x - 1) / (x * x - 4) - 1 / (2 - x) >= 3 / (2 + x) + 2 - 1e-12
        assert dobre == (-3 <= x < -2 or 2 < x <= 2.5), x


@sprawdza("probna-2022-grudzien#9")
def _():
    def war(m):
        _d, x = kw(1, -(m - 4), m * m - 7 * m + 12)
        return bool(x) and x[0] ** 3 + x[1] ** 3 < 5 * x[0] ** 2 * x[1] + 5 * x[0] * x[1] ** 2

    siatka(war, lambda m: 20 / 7 < m < 4, -5, 10, pomin=(20 / 7, 4, 8 / 3))


@sprawdza("probna-2022-grudzien#10")
def _():
    a = 1.0
    H = a / 2 * math.tan(math.acos(sq(10) / 10))
    S = (0, 0, H)
    # punkt E na SM, dla którego NE ⟂ SM
    M, N = (-0.5, 0, 0), (0.5, 0, 0)
    u = minus(S, M)
    s = il(minus(N, M), u) / il(u, u)
    E = tuple(m + s * d for m, d in zip(M, u))
    bliskie(il(minus(N, E), u), 0, 1e-9)
    gora = 1 - s  # skala PQ względem AD
    bliskie((1 + gora) / 2 * math.dist(N, E), 27 * sq(10) / 100)


@sprawdza("probna-2022-grudzien#11")
def _():
    AB, CD, bok = 234 / 25, 6, 6
    h = sq(bok**2 - ((AB - CD) / 2) ** 2)
    A, B, C = (0, 0), (AB, 0), ((AB + CD) / 2, h)
    a, b, c = math.dist(B, C), math.dist(A, C), AB
    pole = abs(B[0] * C[1]) / 2
    bliskie(a * b * c / (4 * pole), 5)
    bliskie((a / b), 5 / 8)
    bliskie((AB + CD) / 2 * h, 27648 / 625)
    bliskie(AB + CD + 2 * bok, 684 / 25)


@sprawdza("probna-2022-grudzien#12")
def _():
    A, B, C = (7, 2), (-5, 14), (1, -1)
    for P in (A, B, C):
        bliskie(P[0] ** 2 / 4 - 1.5 * P[0] + 0.25, P[1])
    bliskie(abs(C[0] + C[1] - 9) / sq(2), 9 * sq(2) / 2)
    bliskie(abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])) / 2, 54)


# --- arkusz przykładowy CKE
@sprawdza("2023-przykladowy-arkusz-cke#1")
def _():
    bliskie(math.log(49, 4), math.log(3, 2) * math.log(7, 3))


@sprawdza("2023-przykladowy-arkusz-cke#2")
def _():
    f = lambda x: (x * x + 3) / (x - 1)
    bliskie(f(-3), -3)
    bliskie(pochodna(f, -3), 0.75)


@sprawdza("2023-przykladowy-arkusz-cke#3")
def _():
    a = [4 * 0.5**i for i in range(100)]
    bliskie(sum(a[:3]), 7)
    bliskie(sum(a), 8)
    assert min(n for n in range(1, 40) if abs((8 - sum(a[:n])) / sum(a[:n])) < 0.001) == 10


@sprawdza("2023-przykladowy-arkusz-cke#4")
def _():
    def war(m):
        _d, x = kw(m - 2, -4 * (m + 3), m + 1)
        if not x:
            return False
        r = [6, *x]
        return len({round(v, 7) for v in r}) == 3 and (all(v > 0 for v in r) or all(v < 0 for v in r))

    siatka(war, lambda m: m < -19 / 3 or (m > 2 and abs(m - 11) > 1e-9), -30, 30, pomin=(2, -19 / 3, 11))


@sprawdza("2023-przykladowy-arkusz-cke#5")
def _():
    for k in range(-1000, 1001):
        assert sum((4 * k + i) ** 3 for i in (1, 2, 3)) % 36 == 0


@sprawdza("2023-przykladowy-arkusz-cke#6.1", "2023-przykladowy-arkusz-cke#6.2")
def _():
    f, gg = lambda x: x * x, lambda x: -0.5 * (x - 0.5) ** 2 + 4
    for x in (-1, 0, 2):
        bliskie(math.dist((-1, 1), (x, gg(x))) ** 2, x**4 / 4 - x**3 / 2 - 13 * x * x / 8 + 39 * x / 8 + 593 / 64)
    x1, x2 = zera(lambda x: gg(x) - f(x), -3, 3)
    brzeg = [(x1 + (x2 - x1) * i / 200000) for i in range(200001)]
    d, K = max((math.dist((-1, 1), (x, h(x))), (x, h(x))) for x in brzeg for h in (f, gg))
    bliskie(d, 5 * sq(2) / 2)
    bliskie(K[0], 1.5, 1e-3)


@sprawdza("2023-przykladowy-arkusz-cke#7")
def _():
    f = lambda x: math.sin(3 * x) - 2 * math.sin(x)
    takie_same(zera(f, -0.001, pi + 0.001), [0, pi / 6, 5 * pi / 6, pi])


@sprawdza("2023-przykladowy-arkusz-cke#8")
def _():
    for a, b in ((4, 1), (9, 4)):
        c, h = (a + b) / 2, sq(a * b)
        A, B, C = (0, 0), (a, 0), ((a + b) / 2, h)
        d, l = math.dist(A, C), a + b + 2 * c
        R = math.dist(B, C) * d * a / (4 * a * h / 2)
        bliskie(R, d * l / (2 * sq(16 * d * d - l * l)))


@sprawdza("2023-przykladowy-arkusz-cke#9")
def _():
    odl = lambda a, b, c: abs(a * 8 + b * 4 + c) / math.hypot(a, b)
    bliskie(odl(4, -3, 0), 4)  # AB przez A i B=(0,0)
    bliskie(4 * 9 - 3 * 12, 0)
    bliskie(odl(0, 1, 0), 4)  # BC: oś Ox
    T = (8, 0)
    bliskie(math.dist(T, (8, 4)), 4)
    A, B = (9, 12), (0, 0)
    AC = (-12 / 5, -1, 12 + 9 * 12 / 5)
    bliskie(odl(*AC), 4)
    C = (-AC[2] / AC[0], 0)
    assert C[0] > 8


@sprawdza("2023-przykladowy-arkusz-cke#10")
def _():
    for a, H in ((2, 3), (5, 1)):
        hs = math.hypot(H, a / 2)
        al = math.asin(a * sq(2) / 4 / hs)
        P = 2 * a * hs
        bliskie(a * a * H / 3, sq(sq(2) / 36 * P**3 * math.sin(al) * math.cos(2 * al)))


@sprawdza("2023-przykladowy-arkusz-cke#11")
def _():
    s = sum(math.comb(15, k) * 3 ** (15 - k) for k in range(11, 16))
    assert s == 123841
