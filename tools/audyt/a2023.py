from audyt import *
from a2024 import kw, siatka

pi, sq = math.pi, math.sqrt


def pole_wielokata(w):
    return abs(sum(w[i][0] * w[i - 1][1] - w[i - 1][0] * w[i][1] for i in range(len(w)))) / 2


def il(u, v):
    return sum(x * y for x, y in zip(u, v))


def minus(p, q):
    return tuple(x - y for x, y in zip(p, q))


# --- maj 2023
@sprawdza("2023-maj#1")
def _():
    m, t = 4.0, 0
    while m >= 1.5:
        m, t = m * 0.81, t + 1
    assert t == 5


@sprawdza("2023-maj#2")
def _():
    w = itertools.product(range(4), repeat=5)  # 0 = wygrana Tomka
    bliskie(sum(p.count(0) >= 4 for p in w) / 4**5, 1 / 64)


@sprawdza("2023-maj#3")
def _():
    f = lambda x: (3 * x * x - 2 * x) / (x * x + 2 * x + 8)
    bliskie(f(-3), 3)
    bliskie(pochodna(f, -3), -8 / 11)
    bliskie(-8 / 11 * -3 + 9 / 11, 3)


@sprawdza("2023-maj#4")
def _():
    for i in range(-20000, 20001):
        x = i / 1000
        y = 4 - x
        assert (x**3 - x * x * y <= x * y * y - y**3 + 1e-9) == (abs(x - 2) < 1e-4), x


@sprawdza("2023-maj#5")
def _():
    B, A, D = (0, 0), (0, 4), (sq(3), 3)
    bliskie(math.dist(A, D), 2)
    bliskie(il(minus(D, B), minus(D, A)), 0, 1e-9)
    t = 1 / (D[0] + D[1])  # przecięcie BD z x + y = 1
    bliskie(math.dist((t * D[0], t * D[1]), D), sq(3) + 1)


@sprawdza("2023-maj#6")
def _():
    f = lambda x: 4 * math.sin(4 * x) * math.cos(6 * x) - 2 * math.sin(10 * x) - 1
    takie_same(zera(f, 0, pi), [7 * pi / 12, 11 * pi / 12])


@sprawdza("2023-maj#7")
def _():
    S, B, H = (0, 3, 3), (6, 0, 0), (0, 6, 6)
    _t, d = minimum(lambda t: math.dist(S, tuple(b + t * (h - b) for b, h in zip(B, H))), 0, 1)
    bliskie(d, sq(6))


@sprawdza("2023-maj#8")
def _():
    AB = 8 * sq(3)
    bliskie(AB / math.sin(pi / 3), 4 / 0.25)
    bliskie(2 * (AB + 5), 16 * sq(3) + 10)


@sprawdza("2023-maj#9")
def _():
    for i in range(-20000, 20001):
        x = i / 1000
        assert (sq(x * x + 4 * x + 4) < 25 / 3 - sq(x * x - 6 * x + 9)) == (-11 / 3 < x < 14 / 3), x


@sprawdza("2023-maj#10")
def _():
    w, suma = [(0, 0), (1, 0), (1, 1), (0, 1)], 0
    for _i in range(300):
        suma += sum(math.dist(w[i], w[i - 1]) for i in range(4))
        w = [tuple(p + (q - p) / 4 for p, q in zip(w[i], w[(i + 1) % 4])) for i in range(4)]
    bliskie(suma, 8 * (4 + sq(10)) / 3)


@sprawdza("2023-maj#11")
def _():
    def war(m):
        _d, x = kw(1, 4, -(m - 3) / (m - 2))
        return bool(x) and x[0] ** 3 + x[1] ** 3 > -28

    siatka(war, lambda m: 11 / 5 < m < 9 / 4, -5, 10, pomin=(2, 2.2, 2.25))


@sprawdza("2023-maj#12.1")
def _():
    for x in (0.3, 1.7, 5):
        bliskie(81 ** math.log(x, 3) + 2 * math.log(sq(27), 2) * math.log(2, 3) / 3 * x * x - 6 * x, x**4 + x * x - 6 * x)


@sprawdza("2023-maj#12.2")
def _():
    x, v = minimum(lambda x: x**4 + x * x - 6 * x, 0, 10)
    bliskie(x, 1, 1e-5)
    bliskie(v, -4)


@sprawdza("2023-maj#13")
def _():
    A, B, C = (0.5, -1.5), (1.5, -0.5), (1.1, -0.3)
    for P in (A, B):
        bliskie(4 * P[0] ** 2 - 7 * P[0] + 1, P[0] - 2)
    bliskie(il(minus(A, C), minus(B, C)), 0, 1e-9)
    u, v = minus(B, A), minus(C, A)
    bliskie((u[0] * v[1] - u[1] * v[0]) / il(u, v), 1 / 3)
    assert C[0] - C[1] - 2 < 0  # nad prostą y = x - 2


# --- czerwiec 2023
@sprawdza("2023-czerwiec#1")
def _():
    bliskie(4 ** math.log(45, 2) - math.log(2023, 3) / math.log(2023, 9), 2023)


@sprawdza("2023-czerwiec#2")
def _():
    n = 9
    razem = sum(max(p.index(i) for i in (0, 1, 2)) - min(p.index(i) for i in (0, 1, 2)) == 2 for p in itertools.permutations(range(n)))
    assert math.factorial(n) == 12 * razem


@sprawdza("2023-czerwiec#3")
def _():
    assert round(sum(math.comb(7, k) * 0.1**k * 0.9 ** (7 - k) for k in (0, 1, 2)), 2) == 0.97


@sprawdza("2023-czerwiec#4")
def _():
    f = lambda x: 2 * x**3 - 4 * x * x + 9 * x
    bliskie(f(2), 18)
    bliskie(pochodna(f, 2), 17)
    takie_same(zera(lambda x: f(x) - 18, -20, 20), [2])


@sprawdza("2023-czerwiec#5")
def _():
    for i in range(1, 100000):
        a = i / 1000
        assert a * a + 16 / a >= 12 - 1e-9


@sprawdza("2023-czerwiec#6")
def _():
    a, b, c = 3, 3, 4  # |BC|=3x, |AC|=3x, |AB|=4x
    p = (a + b + c) / 2
    # okrąg dopisany do boku BC: długość stycznej z A to p, z B to p - c, z C to p - b
    assert (p, p - c, p - b) == (5, 1, 2)


@sprawdza("2023-czerwiec#7")
def _():
    S = sum(2 * 6 * (-3 / 5) ** i for i in range(400))
    bliskie(S, 7.5)
    takie_same(zera(lambda x: 2 * x * (x - 1) / (x + 2) - 7.5, 4.001, 100) + zera(lambda x: 2 * x * (x - 1) / (x + 2) - 7.5, -100, -2.001), [6])


@sprawdza("2023-czerwiec#8")
def _():
    f = lambda x: math.sin(5 * x) + math.cos(x)
    takie_same(zera(f, -pi / 2 + 1e-4, pi / 2 - 1e-4), [-5 * pi / 12, -pi / 8, -pi / 12, pi / 4, 3 * pi / 8])


@sprawdza("2023-czerwiec#9")
def _():
    S, u = (1, 2), (0.6, 0.8)
    A, B = (S[0] - 5 * u[0], S[1] - 5 * u[1]), (S[0] + 5 * u[0], S[1] + 5 * u[1])
    for P in (A, B):
        bliskie(4 * P[0] - 3 * P[1] + 2, 0)
    D = (A[0] + 8 * u[0], A[1] + 8 * u[1])
    C = (D[0] - 4 * u[1], D[1] + 4 * u[0])
    bliskie((C[0] - 1) ** 2 + (C[1] - 2) ** 2, 25)
    bliskie(pole_wielokata([A, B, C]), 20)


@sprawdza("2023-czerwiec#10")
def _():
    def war(m):
        _d, x = kw(m, -(m + 1), -2 * m + 3)
        return bool(x) and min(map(abs, x)) > 1e-12 and 1 / x[0] ** 2 + 1 / x[1] ** 2 < 1

    siatka(war, lambda m: -4 - 2 * sq(6) < m < 1 / 9, -15, 5, pomin=(0, 1 / 9, -4 - 2 * sq(6), 1, 1.5))


@sprawdza("2023-czerwiec#11")
def _():
    a, b, c = 1, 3, 9
    assert b * b == a * c and 2 * (2 * b) == 2 * a + c + 1 and c - b == 6


@sprawdza("2023-czerwiec#12")
def _():
    D, B, E = (-4, 0), (4, 0), (-2, 0)
    x = -1
    A = (x, -sq(16 - x * x))
    bliskie(math.dist(A, E), 4)
    d = minus(E, A)
    t = -2 * il(A, d) / il(d, d)
    C = (A[0] + t * d[0], A[1] + t * d[1])
    bliskie(math.dist(B, E), 3 * math.dist(D, E))
    for a, b, w in ((A, B, 2 * sq(10)), (B, C, 3 * sq(6)), (C, D, sq(10)), (D, A, 2 * sq(6))):
        bliskie(math.dist(a, b), w)


@sprawdza("2023-czerwiec#13")
def _():
    d = 3.0
    h, v = minimum(lambda h: -2 * (d * d - h * h) * h, 0, d)
    bliskie(h, d * sq(3) / 3, 1e-5)
