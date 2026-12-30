from audyt import *

pi, sq = math.pi, math.sqrt


def k(n):
    return sprawdza(f"spr{n}")


@k("1#1")
def _():
    a = math.log2(3)
    bliskie(math.log(24, 6), (3 + a) / (1 + a))


@k("1#2")
def _():
    assert all((n ** 4 - 1) % 16 == 0 for n in range(-99, 100, 2))


@k("1#3")
def _():
    for i in range(-800, 800):
        x = i / 100
        assert (abs(x - 1) + abs(x + 3) <= 6 + 1e-9) == (-4 - 1e-9 <= x <= 2 + 1e-9), x


@k("1#4")
def _():
    f = lambda m: 4 * m * m - 2 * (m + 6) - 30
    z = [m for m in zera(f, -10.0137, 10) if 4 * m * m - 4 * m - 24 > 0]
    takie_same(z, [-3, 3.5])


@k("1#5")
def _():
    W = lambda x: x ** 3 + 2 * x * x + 3 * x - 6
    assert W(1) == 0 and W(-1) == -8
    takie_same(zera(W, -10.0137, 10), [1])


@k("1#6")
def _():
    for i in range(-900, 900):
        x = i / 100 + 0.0031
        assert ((2 * x + 1) / (x - 1) >= x + 1) == (x <= 1 - sq(3) or 1 < x <= 1 + sq(3)), x


@k("2#1")
def _():
    assert 1 + 2 * 3 == 7 and 1 + 7 * 3 == 22 and sum(1 + 3 * i for i in range(20)) == 590


@k("2#2")
def _():
    x = (3 + sq(3)) / 2
    bliskie(sum(x ** -i for i in range(200)), 2 * x - 3)


@k("2#3")
def _():
    w = [(a, a * q, a * q * q) for a, q in ((2, 3), (18, 1 / 3))]
    for x, y, z in w:
        bliskie(x + y + z, 26)
        bliskie(2 * (y + 6), x + 1 + z + 3)


@k("2#4")
def _():
    a = pi - math.asin(0.6)
    bliskie(math.tan(a), -0.75)
    bliskie(math.cos(2 * a), 7 / 25)


@k("2#5")
def _():
    f = lambda x: math.sin(2 * x) - math.cos(x)
    takie_same(zera(f, 0.0013, 2 * pi), [pi / 6, pi / 2, 5 * pi / 6, 3 * pi / 2])


@k("2#6")
def _():
    for x in (0.3, 1.1, 2.5, 4.0):
        bliskie((1 - math.cos(2 * x)) / math.sin(2 * x), math.tan(x))


@k("3#1")
def _():
    c = sq(25 + 64 - 2 * 40 * math.cos(pi / 3))
    s = (13 + c) / 2
    P = sq(s * (s - 5) * (s - 8) * (s - c))
    bliskie(P, 10 * sq(3))
    bliskie(P / s, sq(3))
    bliskie(5 * 8 * c / (4 * P), 7 * sq(3) / 3)


@k("3#2")
def _():
    A, B, C, D = (0, 0), (10, 0), (7, 4), (1, 4)
    t = 10 / (10 + 6)
    S = (C[0] * t, C[1] * t)
    pole = lambda p, q, r: abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) / 2
    bliskie(pole(A, D, S), pole(B, C, S))


@k("3#3")
def _():
    bliskie(sq(36 + 100 - 120 * math.cos(2 * pi / 3)), 14)
    bliskie(sq(36 + 100 - 120 * math.cos(pi / 3)), 2 * sq(19))


@k("3#4")
def _():
    for C in (23, -27):
        bliskie(abs(3 * 2 + 4 * -1 + C) / 5, 5)
    assert 2 ** 2 + 1 + 20 == 25


@k("3#5")
def _():
    takie_same(zera(lambda x: (1 - x) * (7 - x) + 2 * 4, -10.0137, 20), [3, 5])


@k("3#6")
def _():
    P, Q = (4, 1), (-4, 5)
    assert (P[1] + Q[1]) / 2 == 2 * (P[0] + Q[0]) / 2 + 3
    assert (Q[0] - P[0]) * 1 + (Q[1] - P[1]) * 2 == 0


@k("4#1")
def _():
    S = (0, 0, 3 * sq(2))
    A, B = (3, 3, 0), (-3, 3, 0)
    bliskie(math.degrees(math.asin(S[2] / math.dist(S, A))), 45)
    bliskie(36 * S[2] / 3, 36 * sq(2))
    bliskie(36 + 4 * 6 * math.dist(S, (0, 3, 0)) / 2, 36 + 36 * sq(3))


@k("4#2")
def _():
    bliskie(pi * 6 * 10, 60 * pi)
    bliskie(pi * 36 * sq(100 - 36) / 3, 96 * pi)


@k("4#3")
def _():
    assert sum(1 for n in range(1000, 10000, 5) if len(set(str(n))) == 4) == 952


@k("4#4")
def _():
    B = [p for p in itertools.product(range(1, 7), repeat=2) if 6 in p]
    bliskie(sum(1 for p in B if sum(p) >= 9) / len(B), 7 / 11)


@k("4#5")
def _():
    w = [(p, q) for p in "bbbbcccccc" for q in "bbbcc" + p]
    bliskie(sum(q == "b" for _, q in w) / len(w), 17 / 30)


@k("4#6")
def _():
    n = sum(1 for p in itertools.product(range(1, 7), repeat=5) if p.count(6) == 2)
    bliskie(n / 6 ** 5, 625 / 3888)


@k("5#1")
def _():
    n = 10 ** 8
    bliskie((3 * n * n - n) / (2 - n * n), -3)


@k("5#2")
def _():
    x = 2 + 1e-8
    bliskie((x ** 3 - 8) / (x * x - 4), 3)


@k("5#3")
def _():
    f = lambda x: x ** 3 - 3 * x * x + 2
    bliskie(pochodna(f, 3), 9)
    assert f(3) == 9 * 3 - 25


@k("5#4")
def _():
    w = [(i / 1000) ** 4 - 8 * (i / 1000) ** 2 + 3 for i in range(-1000, 3001)]
    bliskie(min(w), -13)
    bliskie(max(w), 12)


@k("5#5")
def _():
    z = zera(lambda x: x ** 3 + 2 * x - 5, -10.0137, 10)
    assert len(z) == 1 and 1 < z[0] < 2


@k("5#6")
def _():
    a, P = minimum(lambda a: 0.5 * (2 - 3 / a) * (3 - 2 * a), -20, -0.05)
    bliskie(a, -1.5, 1e-4)
    bliskie(P, 12)
