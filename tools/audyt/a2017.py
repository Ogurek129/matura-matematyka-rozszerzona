from audyt import *
from a2019 import kat
from a2022 import trig
from a2023 import il, minus, pole_wielokata
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt


# --- maj 2017
@sprawdza("2017-maj#1")
def _():
    bliskie((sq(2 - sq(3)) - sq(2 + sq(3))) ** 2, 2)


@sprawdza("2017-maj#2")
def _():
    n = 1e8
    bliskie((n * n - 10 * n) * (2 - 3 * n) / (2 * n**3 + n * n + 3), -1.5, 1e-6)


@sprawdza("2017-maj#3")
def _():
    C, D, A, B = (0, 1), (0, 0), (-1, 0), (sq(3), 0)
    bliskie(math.dist(B, C), 2)
    bliskie(kat(C, A, B) / 2, 52.5)


@sprawdza("2017-maj#4")
def _():
    A, B = (-13, 22), (-4, 7)
    assert minus(B, A) == (9, -15)


@sprawdza("2017-maj#5")
def _():
    W = lambda x: x**3 - 2 * x * x + 0.125 * x + 0.75
    bliskie(W(2), 1)


@sprawdza("2017-maj#6")
def _():
    f = lambda x: (x - 1) / (x * x + 1)
    bliskie(pochodna(f, 1), 0.5, 1e-5)


@sprawdza("2017-maj#7")
def _():
    for _i in range(100000):
        x, y = random.uniform(-9, 9), random.uniform(-9, 9)
        assert x * x * y * y + 2 * x * x + 2 * y * y - 8 * x * y + 4 > 0


@sprawdza("2017-maj#8")
def _():
    a, c, beta = 5.0, 7.0, 1.1
    B, A, C = (0, 0), (c, 0), (a * math.cos(beta), a * math.sin(beta))
    t = a / (a + c)  # AE/EC = c/a
    E = (C[0] + t * (A[0] - C[0]), C[1] + t * (A[1] - C[1]))
    bliskie(kat(B, A, E), kat(B, E, C), 1e-6)
    bliskie(math.dist(B, E), 2 * a * c * math.cos(beta / 2) / (a + c))


@sprawdza("2017-maj#9")
def _():
    H = 2 * sq(6)
    V = [(0, 0, 0), (6, 0, 0), (3, 3 * sq(3), 0), (3, sq(3), H)]
    bliskie(math.dist(V[0], V[3]), 6)
    r = H / 4
    bliskie((1 - (8 / 27) ** (1 / 3)) * H - r, sq(6) / 6)


@sprawdza("2017-maj#10")
def _():
    trig(lambda x: math.cos(2 * x) + 3 * math.cos(x) + 2, 0.5, 3.0, [2 * pi / 3])
    trig(lambda x: math.cos(2 * x) + 3 * math.cos(x) + 2, 3.3, 6, [4 * pi / 3])
    bliskie(math.cos(2 * pi) + 3 * math.cos(pi), -2)


@sprawdza("2017-maj#11")
def _():
    ile = sum(a * b * c % 4 == 0 for a, b, c in itertools.product(range(1, 9), repeat=3))
    bliskie(ile / 512, 11 / 16)


@sprawdza("2017-maj#12")
def _():
    def war(m):
        _d, x = kw(4, -6 * m, (2 * m + 3) * (m - 3))
        if not x or len(x) < 2 or abs(x[0] - x[1]) < 1e-9:
            return False
        x1, x2 = sorted(x)
        return (4 * x1 - 4 * x2 - 1) * (4 * x1 - 4 * x2 + 1) < 0

    siatka(war, lambda m: -6.5 < m < -5.5 and abs(m + 6) > 1e-6, -9, -3, pomin=(-6.5, -6, -5.5))


@sprawdza("2017-maj#13")
def _():
    S = (0, 1 / 3)
    bliskie(S[0] - 3 * S[1] + 1, 0)
    bliskie(math.dist(S, (-5, 3)), 17 / 3)
    bliskie(math.dist(S, (0, 6)), 17 / 3)


@sprawdza("2017-maj#14")
def _():
    for a, b, c in ((5, 9, 13), (31 / 2, 9, 5 / 2)):
        assert a + b + c == 27 and b - a == c - b and b * b == (a - 2) * (2 * c + 1)


@sprawdza("2017-maj#15")
def _():
    P = 10.0
    r, v = minimum(lambda r: -(P * r / 2 - pi * r**3), 0, sq(P / (2 * pi)))
    bliskie(r, sq(P / (6 * pi)), 1e-5)
    bliskie(-v, 2 * pi * (P / (6 * pi)) ** 1.5)


# --- czerwiec 2017
@sprawdza("2017-czerwiec#1")
def _():
    takie_same([x for x in range(-30, 31) if abs(abs(x - 4) - 2) == 2], [0, 4, 8])


@sprawdza("2017-czerwiec#2")
def _():
    bliskie(math.log(25, 4) + math.log(10, 2), math.log(50, 2))


@sprawdza("2017-czerwiec#3")
def _():
    for i, s in enumerate((-2, 12)):
        bliskie(s + 5 / 3 * ((1, 3)[i] - s), (3, -3)[i])


@sprawdza("2017-czerwiec#4")
def _():
    bliskie(pochodna(lambda x: x / (2 * x - 8), sq(2) + 4), -1, 1e-5)


@sprawdza("2017-czerwiec#5")
def _():
    bliskie(sum((1 / 7) * (3 / 7) ** i for i in range(100)), 0.25)


@sprawdza("2017-czerwiec#6")
def _():
    _x, v = minimum(lambda x: (x + 1) * (x - 12), -1, 12)
    bliskie(-v, 42.25)


@sprawdza("2017-czerwiec#7")
def _():
    for x in range(-30, 31):
        for y in range(-90, 91):
            assert 5 * x * x + y * y - 4 * x * y + 6 * x + 9 >= 0


@sprawdza("2017-czerwiec#8")
def _():
    # gamma = 60°, alfa = 40°, beta = 80°
    A, B = (0, 0), (10, 0)
    al, be = math.radians(40), math.radians(80)
    AC = 10 * math.sin(be) / math.sin(math.radians(60))
    C = (AC * math.cos(al), AC * math.sin(al))
    a, b, c = math.dist(B, C), math.dist(A, C), 10
    S = tuple((a * A[i] + b * B[i] + c * C[i]) / (a + b + c) for i in range(2))
    D = tuple(B[i] + c / (c + b) * (C[i] - B[i]) for i in range(2))
    E = tuple(A[i] + c / (c + a) * (C[i] - A[i]) for i in range(2))
    bliskie(kat(S, D, E) + kat(C, D, E), 180, 1e-6)


@sprawdza("2017-czerwiec#9")
def _():
    ile = sum(set(str(n)) <= set("012") and n % 15 == 0 for n in range(10000, 100000))
    assert ile == 18


@sprawdza("2017-czerwiec#10")
def _():
    a = [3 * n + 2 for n in range(1, 9)]
    b = [3 * 5 ** (n - 1) for n in range(1, 4)]
    assert a[0] == b[1] / b[0] and b[0] == a[1] - a[0] and sum(a) == 124 and b[0] + b[1] == 18


@sprawdza("2017-czerwiec#11")
def _():
    f = lambda x: 3 * math.sin(x - pi / 4) + math.cos(x + pi / 4) - 1
    trig(f, 0.001, 2 * pi, [5 * pi / 12, 13 * pi / 12])


@sprawdza("2017-czerwiec#12")
def _():
    for a, b in ((24, 3), (12, 6)):
        bliskie(8 / a + 2 / b, 1)
        assert a * b / 2 == 36


@sprawdza("2017-czerwiec#13")
def _():
    def war(m):
        _d, x = kw(1, -3 * m, 2 * m * m + 1)
        return bool(x) and len(x) == 2 and abs(x[0] - x[1]) > 1e-9 and max(x) < 3

    siatka(war, lambda m: m < -2, -8, 8, pomin=(-2, 2, 2.5))


@sprawdza("2017-czerwiec#14")
def _():
    A, B = (-6, 0), (6, 0)
    C, D = (3, 3 * sq(3)), (-3, 3 * sq(3))
    bliskie(math.dist(A, D), 6)
    t = 12 / (12 + 6)
    P = (A[0] + t * (C[0] - A[0]), t * C[1])
    r = 2 * pole_wielokata([A, B, P]) / (math.dist(A, B) + math.dist(B, P) + math.dist(P, A))
    bliskie(pi * r * r, 36 * pi * (7 - 4 * sq(3)))


@sprawdza("2017-czerwiec#15")
def _():
    war = lambda x: 4 * (3 * x + 4 / x**2) < 28
    siatka(war, lambda x: 1 < x < 2, 0.05, 4, pomin=(1, 2))
    x, _v = minimum(lambda x: 2 * (2 * x * x + x * 4 / x**2 + 2 * x * 4 / x**2), 1, 2)
    bliskie(x, 3 ** (1 / 3), 1e-5)
