from audyt import *

pi, sq = math.pi, math.sqrt


def kw(a, b, c):
    d = b * b - 4 * a * c
    return (d, ((-b - sq(d)) / (2 * a), (-b + sq(d)) / (2 * a))) if d > 0 else (d, None)


def siatka(warunek, zbior, lo=-30, hi=30, pomin=(), n=60000):
    """Porównuje zbiór z odpowiedzi z bezpośrednim warunkiem na gęstej siatce parametru."""
    for i in range(n + 1):
        m = lo + (hi - lo) * i / n
        if any(abs(m - p) < 1e-3 for p in pomin):
            continue
        assert warunek(m) == zbior(m), m


# --- maj 2024
@sprawdza("2024-maj#1")
def _():
    k = (3 / 4) ** (-1 / 10)
    assert round(60 * k**-15 + 20) == 59


@sprawdza("2024-maj#2")
def _():
    f = lambda x: (x**3 - 8) / (x - 2) ** 2
    assert f(2 - 1e-6) < -1e6


@sprawdza("2024-maj#3")
def _():
    assert round(sum(math.comb(10, k) * 0.01**k * 0.99 ** (10 - k) for k in (0, 1)), 3) == 0.996


@sprawdza("2024-maj#4")
def _():
    f = lambda x: (x**3 - 3 * x + 2) / x
    bliskie(pochodna(f, 2), 3.5)
    bliskie(3.5 * 2 - 5, f(2))


@sprawdza("2024-maj#5")
def _():
    a, b = math.log(4, 5), math.log(3, 4)
    bliskie(math.log(80, 12), (2 * a + 1) / (a * (1 + b)))


@sprawdza("2024-maj#6")
def _():
    n = 0
    for x in range(10000, 100000):
        s = str(x)
        n += len(set(s)) == 5 and sum(int(c) % 2 for c in s) == 3
    assert n == 11040


@sprawdza("2024-maj#7")
def _():
    x, y, z = 5, 20, 80
    assert x + y + z == 105 and y * y == x * z and z == x + 5 * (y - x)


@sprawdza("2024-maj#8")
def _():
    for al in (0.2, 0.5, 0.9):
        A, B = al, 2 * al
        a, b, c = math.sin(A), math.sin(B), math.sin(pi - A - B)
        bliskie(b * b, a * a + c * a)


@sprawdza("2024-maj#9")
def _():
    pole = lambda w: abs(sum(w[i][0] * w[i - 1][1] - w[i - 1][0] * w[i][1] for i in range(len(w)))) / 2
    A, C, E, F, G = (0, 0), (1, 1), (0.5, 1), (1 / 3, 2 / 3), (0.5, 0.5)
    bliskie(pole([A, G, F]), 1 / 12)
    bliskie(pole([C, E, F, G]), 1 / 6)


@sprawdza("2024-maj#10")
def _():
    f = lambda x: math.sin(4 * x) - math.sin(2 * x) - 4 * math.cos(x) ** 2 + 3
    pkt = [pi / 6, pi / 4, 5 * pi / 6, 7 * pi / 6, 5 * pi / 4, 11 * pi / 6]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    s = [abs(f(2 * pi * i / 200000)) for i in range(200001)]
    assert sum(s[i] < 1e-3 and s[i] <= s[i - 1] and s[i] < s[i + 1] for i in range(1, 200000)) == 6


@sprawdza("2024-maj#11")
def _():
    for S in ((6, 7), (-4, -3)):
        assert S[1] == S[0] + 1
        AB = sq(math.dist(S, (1, 2)) ** 2 - 5)
        bliskie(AB * sq(5), 15)


@sprawdza("2024-maj#12")
def _():
    def war(m):
        d, x = kw(1, -(3 * m + 1), 2 * m * m + m + 1)
        if not x:
            return False
        a, b = x
        return a**3 + b**3 + 3 * a * b * (a + b - 3) <= 3 * m - 7 + 1e-9

    siatka(war, lambda m: m < -3, pomin=(-3, 1))


@sprawdza("2024-maj#13.1")
def _():
    for a in (2, 7, 12):
        H = 3456 / (a * a * sq(3) / 4)
        bliskie(a * a * sq(3) / 2 + 3 * a * H, a * a * sq(3) / 2 + 13824 * sq(3) / a)


@sprawdza("2024-maj#13.2")
def _():
    a, p = minimum(lambda a: a * a * sq(3) / 2 + 13824 * sq(3) / a, 0.1, 8 * sq(3))
    bliskie(a, 8 * sq(3))
    bliskie(p, 1728 + 96 * sq(3))


# --- czerwiec 2024
@sprawdza("2024-czerwiec#1")
def _():
    bliskie(8 / 9 * 2 ** (-0.05 * 120) + 1 / 9, 1 - 0.875)


@sprawdza("2024-czerwiec#2")
def _():
    x = 3 - 1e-7
    bliskie(abs(x - 3) / (x * x - 9), -1 / 6, 1e-6)


@sprawdza("2024-czerwiec#3")
def _():
    f = lambda x: (2 * x + 1) / (x - 4)
    bliskie(f(7), 5)
    bliskie(pochodna(f, 7), -1)


@sprawdza("2024-czerwiec#4")
def _():
    B = [w for w in itertools.product("OR", repeat=10) if w.count("O") == 3]
    bliskie(sum("OOO" in "".join(w) for w in B) / len(B), 1 / 15)


@sprawdza("2024-czerwiec#5")
def _():
    for i in range(1, 10000):
        a = i / 10000
        assert 1 / (2 * a + 1 - a) + 1 / (a + 2 * (1 - a)) >= 4 / 3 - 1e-12


@sprawdza("2024-czerwiec#6")
def _():
    for _i in range(10000):
        b = random.uniform(0.1, 10)
        a = b + random.uniform(0.01, 10)
        c = (a + b) / 2
        h = sq(c * c - ((a - b) / 2) ** 2)
        assert (a + b) / 2 * h > a * b


@sprawdza("2024-czerwiec#7")
def _():
    a = [12 * 0.5**i for i in range(200)]
    bliskie(sum(a[::2]), 16)
    bliskie(a[0] + a[2], 2.5 * a[1])


@sprawdza("2024-czerwiec#8")
def _():
    x = sq(21) - 3
    a, b, c = 4 * sq(3), x, 6
    pole = sq((a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)) / 4
    bliskie(a * b * c / (4 * pole), 4)
    assert a > b and a > c


@sprawdza("2024-czerwiec#9")
def _():
    f = lambda x: math.sin(6 * x) + sq(3) * math.sin(5 * x) + math.sin(4 * x)
    wzor = {round(k * pi / 5, 9) for k in range(10)} | {round(5 * pi / 6, 9), round(7 * pi / 6, 9)}
    takie_same(zera(f, -0.001, 2 * pi - 0.001), list(wzor))


@sprawdza("2024-czerwiec#10")
def _():
    a, H = 1.0, sq(2)
    A, B, C = (0, 0, 0), (a, 0, H), (a / 2, a * sq(3) / 2, H)
    cos = sum(x * y for x, y in zip(B, C)) / (math.dist(A, B) * math.dist(A, C))
    bliskie(sq(1 - cos * cos), sq(11) / 6)


@sprawdza("2024-czerwiec#11")
def _():
    A, B, C = (-3, 7), (2, -8), (6, -2)
    for P in (A, B):
        assert 3 * P[0] + P[1] + 2 == 0 and P[0] ** 2 - 2 * P[0] - 8 == P[1]
    assert C[1] == -C[0] / 2 + 1
    bliskie(abs(3 * C[0] + C[1] + 2) / sq(10), 9 * sq(10) / 5)
    bliskie(math.dist(B, C), 2 * sq(13))


@sprawdza("2024-czerwiec#12")
def _():
    dobre = [1, -1 - 2 * sq(42) / 3]
    for m in dobre:
        _d, x = kw(3 - m, m + 1, -((m + 1) ** 2))
        bliskie(x[0] ** 2 + x[1] ** 2, x[0] * x[1] + 7)

    def f(m):
        _d, x = kw(3 - m, m + 1, -((m + 1) ** 2))
        return x[0] ** 2 + x[1] ** 2 - x[0] * x[1] - 7 if x else float("nan")

    znalezione = [m for m in zera(f, -30, -1.001) + zera(f, -0.999, 2.999) if abs(f(m)) < 1e-6]
    takie_same(znalezione, dobre)


@sprawdza("2024-czerwiec#13.1", "2024-czerwiec#13.2")
def _():
    V = lambda R: (R * sq(3)) ** 2 * sq(3) / 4 * (6 - R) / 3
    bliskie(V(2), sq(3) / 4 * (6 * 4 - 8))
    R, v = minimum(lambda R: -V(R), 0.01, 5.99)
    bliskie(R, 4, 1e-5)
    bliskie(-v, 8 * sq(3))


# --- próbna grudzień 2024
@sprawdza("probna-2024-grudzien#1")
def _():
    Q0 = 2 * (1 / 3) ** 4
    bliskie(Q0 * 3**6, 18)
    bliskie(Q0 * 3**5, 6)


@sprawdza("probna-2024-grudzien#2")
def _():
    # okrąg styczny do ramion: AM = BN tylko gdy |AC| = |BC|
    def odcinki(C):
        A, B = (0, 0), (1, 0)
        b, a = math.dist(A, C), math.dist(B, C)
        I = ((a * A[0] + b * B[0] + C[0]) / (a + b + 1), (a * A[1] + b * B[1] + C[1]) / (a + b + 1))
        # środek na dwusiecznej kąta C, promień = odległość od boków AC, BC
        S = (C[0] + 1.15 * (I[0] - C[0]), C[1] + 1.15 * (I[1] - C[1]))
        r = abs((C[0] - A[0]) * (S[1] - A[1]) - (C[1] - A[1]) * (S[0] - A[0])) / b
        d = r * r - S[1] ** 2
        assert d > 0
        return S[0] - sq(d), 1 - (S[0] + sq(d))

    AM, BN = odcinki((0.5, 0.8))
    bliskie(AM, BN)
    AM, BN = odcinki((0.4, 0.8))
    assert abs(AM - BN) > 1e-3


@sprawdza("probna-2024-grudzien#3")
def _():
    r, h = sq(6), 3 * sq(2)
    bliskie(2 * r * h, 12 * sq(3))
    bliskie(2 * pi * r * r + 2 * pi * r * h, 12 * pi * (sq(3) + 1))
    bliskie(pi * r * r * h, 18 * sq(2) * pi)


@sprawdza("probna-2024-grudzien#4")
def _():
    bliskie(1 / (math.log(35, 2) + 1) + 1 / (math.log(140, 7) - math.log(2, 7)) + 1 / (math.log(7, 5) + math.log(2, 5) + 1), 1)


@sprawdza("probna-2024-grudzien#5")
def _():
    osoby = [(w, i < n) for w, ile, n in ((1, 350, 245), (0, 650, 260)) for i in range(ile)]
    N = [w for w, niem in osoby if niem]
    assert round(sum(N) / len(N), 2) == 0.49


@sprawdza("probna-2024-grudzien#6")
def _():
    f = lambda x: abs(4 * x - 8) + abs(x - 2) - abs(2 - x) - abs(x + 2) - 4
    takie_same(zera(f, -50, 50, 100000), [2 / 5, 14 / 3])


@sprawdza("probna-2024-grudzien#7")
def _():
    for z in (1, -1):
        C = (-1 + z * sq(5), 3 + z * 3 * sq(5))
        bliskie((C[0] + 1) ** 2 + (C[1] - 3) ** 2, 50)
        bliskie(math.dist(C, (6, 4)), math.dist(C, (-6, 8)))


@sprawdza("probna-2024-grudzien#8")
def _():
    n = 10**6
    bliskie((n + 1) ** 2 / math.comb(n, 2), 2, 1e-4)
    assert sum(range(1, 2 * 100 + 2, 2)) == 101**2


@sprawdza("probna-2024-grudzien#9")
def _():
    f = lambda x: math.sin(x) ** 4 - math.sin(x) * math.cos(x) + math.cos(x) ** 4
    pkt = [-3 * pi / 4, pi / 4, 5 * pi / 4]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    s = [f(-pi + 3 * pi * i / 300000) for i in range(300001)]
    assert min(s) > -1e-9
    assert sum(s[i] < 1e-3 and s[i] <= s[i - 1] and s[i] < s[i + 1] for i in range(1, 300000)) == 3


@sprawdza("probna-2024-grudzien#10")
def _():
    a = lambda n: 14 - 3 * (n - 1)
    assert a(3) + a(5) == 10
    x, y, z = 2 * a(1) + 4, a(4) - 1, -a(7) / 8
    assert (x, y, z) == (32, 4, 0.5) and y * y == x * z


@sprawdza("probna-2024-grudzien#11")
def _():
    def war(m):
        _d, x = kw(1, -3, -m * m + m + 3)
        return bool(x) and abs(x[0] ** 2 - x[1] ** 2) <= 12 + 1e-9

    siatka(war, lambda m: 0.5 - sq(5) <= m < -0.5 or 1.5 < m <= 0.5 + sq(5), -6, 6, pomin=(-0.5, 1.5, 0.5 - sq(5), 0.5 + sq(5)))


@sprawdza("probna-2024-grudzien#12")
def _():
    for al in (0.55, 0.7, 0.75):
        A, B = (0, 0), (1, 0)
        t = math.tan(al) / (math.tan(al) + math.tan(2 * al))
        C = (t, t * math.tan(2 * al))
        beta = math.atan2(C[1], 0.5 - C[0])  # kąt ADC
        bliskie(math.tan(math.atan2(C[1], B[0] - C[0])), math.tan(al))
        bliskie(math.tan(beta) / math.sin(2 * al), 2)


@sprawdza("probna-2024-grudzien#13.1", "probna-2024-grudzien#13.2")
def _():
    f = lambda x: (12 * x - 84) / (x - 8)
    pole = lambda x: abs(7 * f(x) - x * 0) / 2 + abs(x * 10.5) / 2
    bliskie(pole(3), 21 / 4 * (9 - 56) / (3 - 8))
    x, _p = minimum(lambda x: -pole(x), 0.01, 6.99)
    bliskie(x, 8 - 2 * sq(2), 1e-5)
    bliskie(f(8 - 2 * sq(2)), 12 - 3 * sq(2))
