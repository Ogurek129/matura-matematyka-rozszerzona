from audyt import *
from a2019 import kat
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt


# --- maj 2018
@sprawdza("2018-maj#1")
def _():
    bliskie(8**0.25 / 2, 2**-0.25)


@sprawdza("2018-maj#2")
def _():
    takie_same([x / 10 for x in range(-200, 201) if abs(abs(abs(x / 10) - 2) - abs(x / 10) - 2) < 1e-9], [0])


@sprawdza("2018-maj#3")
def _():
    bliskie(2 * math.log(10, 5) - 1 / math.log(5, 20), 1)


@sprawdza("2018-maj#4")
def _():
    x = 3 - 1e-7
    assert (-x + 2) / (x * x - 5 * x + 6) > 1e6


@sprawdza("2018-maj#5")
def _():
    f = lambda x: (3 * x + 7) / (x + 5)
    for t in (0.5, 2, 9):
        bliskie(f(-5 + t) + f(-5 - t), 6)
    assert int(5 / 3 * 100) == 166


@sprawdza("2018-maj#6")
def _():
    f = lambda x: sq(3) * x * x - 1
    bliskie(pochodna(f, 1 / 6), math.tan(pi / 6), 1e-5)
    bliskie(f(1 / 6), sq(3) / 36 - 1)


@sprawdza("2018-maj#7")
def _():
    A, B, C = (0, 0), (10, 0), (7, 9)
    a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    I = tuple((a * A[i] + b * B[i] + c * C[i]) / (a + b + c) for i in range(2))

    def odbij(P, V):
        u = minus(I, V)
        v = minus(P, V)
        t = il(u, v) / il(u, u)
        return tuple(2 * (V[i] + t * u[i]) - P[i] for i in range(2))

    K = (c * b / (a + b), 0)
    L = odbij(K, A)
    M = odbij(L, C)
    N = odbij(M, B)
    bliskie(N[1], 0, 1e-9)
    assert abs(N[0] - K[0]) > 0.1
    for P in (L, M, N):
        bliskie(math.dist(I, P), math.dist(I, K))


@sprawdza("2018-maj#8")
def _():
    for k in range(-30, 31):
        for m in range(-30, 31):
            assert (k**3 * m - k * m**3) % 6 == 0


@sprawdza("2018-maj#9")
def _():
    ile = sum(all(not (p[i] % 2 == 0 and p[i + 1] % 2 == 0) for i in range(7)) for p in itertools.permutations((1, 2, 3, 4, 5, 6, 7, 9)))
    bliskie(ile / math.factorial(8), 5 / 14)


@sprawdza("2018-maj#10")
def _():
    bliskie(pi * 10 * (36 + 72 + 144) / 3, 840 * pi)
    A, C = (-12, 0), (6, 10)
    bliskie((C[0] - A[0]) / math.dist(A, C), 9 * sq(106) / 106)


@sprawdza("2018-maj#11")
def _():
    f = lambda x: math.sin(6 * x) + math.cos(3 * x) - 2 * math.sin(3 * x) - 1
    pkt = [0, 7 * pi / 18, 11 * pi / 18, 2 * pi / 3]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    # w 2π/3 funkcja tylko dotyka zera, więc zamiast zmian znaku szukamy małych |f|
    for i in range(0, 100001):
        x = i / 100000 * pi
        assert abs(f(x)) > 1e-7 or min(abs(x - p) for p in pkt) < 1e-3, x


@sprawdza("2018-maj#12")
def _():
    def war(m):
        _d, x = kw(1, m + 1, 1 - m * m)
        if not x or len(x) < 2 or abs(x[0] - x[1]) < 1e-9:
            return False
        return x[0] ** 3 + x[1] ** 3 > -7 * x[0] * x[1]

    siatka(war, lambda m: m < -3 or 0.6 < m < 0.75, -8, 6, pomin=(-3, -1, 0.6, 0.75))


@sprawdza("2018-maj#13")
def _():
    a = [3 * (-2) ** i for i in range(20)]
    assert a[2] + a[5] == -84 and a[3] + a[6] == 168
    takie_same([n for n in range(1, 21) if sum(a[:n]) == 32769], [15])


@sprawdza("2018-maj#14")
def _():
    A, B, C = (7, -1), (-17 / 5, 31 / 5), (-3, -13 / 3)
    bliskie(math.dist(A, C), math.dist(B, C))
    for P, Q in ((A, B), (B, C), (C, A)):
        bliskie(2 * pole_wielokata([(0, 0), P, Q]) / math.dist(P, Q), sq(10))
    bliskie(sum(math.copysign(1, P[0] * Q[1] - P[1] * Q[0]) for P, Q in ((A, B), (B, C), (C, A))) ** 2, 9)


@sprawdza("2018-maj#15")
def _():
    def L(a):
        h = 2 - a
        b = h * h / a
        return a + b + 2 * math.hypot(h, (a - b) / 2)

    for a in (1.2, 1.5, 1.9):
        bliskie(L(a), (4 * a * a - 8 * a + 8) / a)
    a, _v = minimum(L, 1, 2)
    bliskie(a, sq(2), 1e-5)
    bliskie((2 - a) / ((a - (2 - a) ** 2 / a) / 2), 1, 1e-4)
