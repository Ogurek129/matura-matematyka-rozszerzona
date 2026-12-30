from audyt import *


# --- maj 2026
@sprawdza("2026-maj#1")
def _():
    n = 10**6
    bliskie(math.comb(n + 2, n - 1) / (n**3 / 2 - 4 * n + 7), 1 / 3, 1e-4)


@sprawdza("2026-maj#2")
def _():
    ok = sum(all((p[i] * p[i + 1] * p[i + 2]) % 3 == 0 for i in range(6)) for p in itertools.permutations(range(1, 9)))
    bliskie(ok / math.factorial(8), 1 / 28)


@sprawdza("2026-maj#3")
def _():
    for _i in range(100000):
        x, y = random.uniform(0.01, 50), random.uniform(0.01, 50)
        assert 1 / x + 1 / y <= x / y**2 + y / x**2 + 1e-9


@sprawdza("2026-maj#4")
def _():
    a = 1.0
    K, L, D, A = (a / 2, 0), (a, a / 2), (0, a), (0, 0)
    M = zera(lambda t: (K[0] - D[0]) * (a - K[0]) + (K[1] - D[1]) * (t - K[1]), 0, a)[0]
    M = (a, M)

    def przetnij(p, q, r, s):
        d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
        t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))

    bliskie(math.dist(przetnij(A, L, D, K), przetnij(A, L, D, M)), math.sqrt(5) / 5 * a)


@sprawdza("2026-maj#5")
def _():
    for i in range(-20000, 20001):
        x = i / 1000
        dobre = abs(2 * x - 6) - abs(x * x - 9) < 0
        assert dobre == (x < -5 or (x > -1 and x != 3)), x


@sprawdza("2026-maj#6")
def _():
    wyrazy = list(range(1, -2026, -2))
    assert len(wyrazy) > 6 and wyrazy[-1] == -2025 and wyrazy[2] ** 2 == wyrazy[1] * wyrazy[5]
    assert sum(wyrazy) == -1026168


@sprawdza("2026-maj#7")
def _():
    f = lambda x: math.sin(6 * x) - 2 * math.sin(2 * x)
    wzor = sorted({round((s + k * math.pi / 2) % math.pi, 9) for k in range(4) for s in (0, math.pi / 12, -math.pi / 12)})
    takie_same(zera(f, -0.001, math.pi - 0.001), [w - math.pi if w > math.pi - 0.001 else w for w in wzor])


@sprawdza("2026-maj#8")
def _():
    a, b = 3 * math.sqrt(6), 9 * math.sqrt(3) / 2
    R = a / math.sqrt(3)
    bliskie(2 * math.pi * R, 6 * math.sqrt(2) * math.pi)
    H = math.sqrt(b * b - R * R)
    S = (0, 0, H)
    A, B, C = [(R * math.cos(k * 2 * math.pi / 3), R * math.sin(k * 2 * math.pi / 3), 0) for k in range(3)]
    minus = lambda p, q: tuple(x - y for x, y in zip(p, q))
    il = lambda p, q: sum(x * y for x, y in zip(p, q))
    bliskie(il(minus(B, S), minus(C, S)) / b / b, 5 / 9)
    c = minus(C, S)

    def rzut(P):
        v = minus(P, S)
        t = il(v, c) / il(c, c)
        return tuple(x - t * y for x, y in zip(v, c))

    u, v = rzut(A), rzut(B)
    bliskie(il(u, v) / math.sqrt(il(u, u) * il(v, v)), 5 / 14)


@sprawdza("2026-maj#9")
def _():
    A, B, C, M = (1, -1), (4, 0), (2, 1), (6 / 5, -3 / 5)
    assert B[0] + 2 * B[1] - 4 == 0 and C[0] + 2 * C[1] - 4 == 0
    bliskie(math.dist(C, A), math.dist(C, B))
    bliskie(math.dist(C, M), 4 * math.dist(A, M))
    bliskie(math.dist(A, M) + math.dist(M, C), math.dist(A, C))
    bliskie(math.dist(M, C) ** 2, 16 / 5)


@sprawdza("2026-maj#10")
def _():
    for i in range(-5000, 5001):
        m = i / 1000
        if m == 0 or abs(m - 1) < 1e-9:
            continue
        d = 4 * m**3
        dobre = d > 0 and all(-2 < (2 * m + z * math.sqrt(d)) / (2 * m * m) < 2 for z in (-1, 1))
        assert dobre == (m > 1), m


@sprawdza("2026-maj#11")
def _():
    x, y = 5, 6
    bliskie(9 + y, x + 10)
    bliskie(math.sqrt(81 + 100 - 90), math.sqrt(x * x + y * y + x * y))
    heron = lambda a, b, c: math.sqrt((a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)) / 4
    p = math.sqrt(91)
    bliskie(heron(9, 10, p) + heron(x, y, p), 30 * math.sqrt(3))


@sprawdza("2026-maj#12.1")
def _():
    for x in (4.5, 5, 7, 10):
        h = zera(lambda h: x * h / 2 / ((x + 2 * math.hypot(h, x / 2)) / 2) - 2, 4.000001, 1000, 200000)[0]
        bliskie(x * h / 2, 2 * x**3 / (x * x - 16))


@sprawdza("2026-maj#12.2")
def _():
    x, p = minimum(lambda x: 2 * x**3 / (x * x - 16), 4.01, 10)
    bliskie(x, 4 * math.sqrt(3), 1e-5)
    bliskie(p, 12 * math.sqrt(3))


@sprawdza("2026-czerwiec#1")
def _():
    a = 16 ** (0.5 * math.log(36, 4) - 2 * math.log(3, 4))
    b = math.log(9, 2) * math.log(5, 3) * math.log(8, 5)
    bliskie(a / (2 * b), 3**-3)


@sprawdza("2026-czerwiec#2")
def _():
    # po pierwszej cyfrze 2 zostaje 8 miejsc: trzy 4, dwie 8, trzy różne nieparzyste
    n = 0
    for czworki in itertools.combinations(range(8), 3):
        reszta = [i for i in range(8) if i not in czworki]
        for osemki in itertools.combinations(reszta, 2):
            n += len(list(itertools.permutations((1, 3, 5, 7, 9), 3)))
    assert n == 33600


@sprawdza("2026-czerwiec#3")
def _():
    g = lambda a: pochodna(lambda x: (a * x * x + x) / (x - 1), a) + a / 2
    takie_same([a for a in zera(g, -10, 0.9) + zera(g, 1.1, 10)], [2], 1e-5)


@sprawdza("2026-czerwiec#4")
def _():
    for _i in range(100000):
        x, y = random.uniform(-20, 20), random.uniform(-20, 20)
        assert x * y + x + y <= x * x + y * y + 1 + 1e-9


@sprawdza("2026-czerwiec#5")
def _():
    for _i in range(2000):
        w, h = random.uniform(1, 5), random.uniform(1, 5)
        A, B, C, D = (-w, 0), (w, 0), (0, h), (0, 0)
        L = (w * random.uniform(0.05, 0.95), 0)
        L = (L[0], h * (1 - L[0] / w))
        kierunek = (h, w)  # prostopadły do BC = (-w, h)
        t = -L[0] / kierunek[0]
        K = (0, L[1] + t * kierunek[1])
        if K[1] <= 0:
            continue

        def kat(p, q, r):
            u, v = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
            return math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v))))

        bliskie(kat(C, A, K), kat(K, D, L), 1e-6)


@sprawdza("2026-czerwiec#6")
def _():
    chleby = [(p, i < r) for p, n, r in ((1, 200, 20), (2, 300, 36), (3, 400, 60)) for i in range(n)]
    razowe = [p for p, razowy in chleby if razowy]
    bliskie(razowe.count(1) / len(razowe), 5 / 29)


@sprawdza("2026-czerwiec#7")
def _():
    wyrazy = [7 * 0.5**i for i in range(200)]
    bliskie(sum(wyrazy), 14)
    bliskie(sum(w**3 for w in wyrazy), 392)


@sprawdza("2026-czerwiec#8")
def _():
    for x, y, z in ((1, 3, 9), (1 / 9, 7 / 9, 49 / 9)):
        bliskie(y * y, x * z)
        bliskie(2 * y, x + z - 4)
        bliskie((y - 1) ** 2, x * (z - 5))


@sprawdza("2026-czerwiec#9")
def _():
    # punkty na okręgu o średnicy AC: CD=1, AD=8
    B, A, C = (0, 0), (0, 4), (7, 0)
    ac = math.dist(A, C)
    u = ((C[0] - A[0]) / ac, (C[1] - A[1]) / ac)
    x = (8**2 - 1 + ac**2) / (2 * ac)
    h = math.sqrt(64 - x * x)
    D = (A[0] + u[0] * x - u[1] * h, A[1] + u[1] * x + u[0] * h)
    if D[0] + D[1] * 7 / 4 < 7:  # D po drugiej stronie AC niż B
        D = (A[0] + u[0] * x + u[1] * h, A[1] + u[1] * x - u[0] * h)
    w = [A, B, C, D]
    pole = abs(sum(w[i][0] * w[i - 1][1] - w[i - 1][0] * w[i][1] for i in range(4))) / 2
    bliskie(pole, 18)
    bliskie(sum(math.dist(w[i], w[i - 1]) for i in range(4)), 20)


@sprawdza("2026-czerwiec#10")
def _():
    f = lambda x: math.sin(x) + math.sin(2 * x) - math.cos(x) - 0.5
    takie_same(zera(f, 0, 2 * math.pi), [math.pi / 6, 5 * math.pi / 6, 2 * math.pi / 3, 4 * math.pi / 3])


@sprawdza("2026-czerwiec#11")
def _():
    for i in range(-20000, 20001):
        m = i / 1000
        d = m * m - 4 * m
        dobre = False
        if d > 0:
            x1, x2 = (-m - math.sqrt(d)) / 2, (-m + math.sqrt(d)) / 2
            dobre = x1**4 + x2**4 + 4 * x1**3 * x2**3 >= 3 - 1e-9
        assert dobre == (m <= -1 or m > 4), m


@sprawdza("2026-czerwiec#12")
def _():
    a, H = 6, 3 * math.sqrt(3)
    bliskie(a * a * H / 3, 36 * math.sqrt(3))
    S, C, D = (0, 0, H), (3, 3, 0), (-3, 3, 0)
    n = (0, -math.sin(math.pi / 6), math.cos(math.pi / 6))  # normalna płaszczyzny przez oś x, 30°

    def przeciecie(P, Q):
        dp, dq = sum(x * y for x, y in zip(P, n)), sum(x * y for x, y in zip(Q, n))
        t = dp / (dp - dq)
        return tuple(p + t * (q - p) for p, q in zip(P, Q))

    M, N = przeciecie(C, S), przeciecie(D, S)
    sciana = (0, H, 3)  # normalna ściany CDS
    bliskie(sum(x * y for x, y in zip(n, sciana)), 0, 1e-9)
    K, L = (-3, 0, 0), (3, 0, 0)
    wys = math.hypot(M[1], M[2])
    bliskie((math.dist(K, L) + math.dist(M, N)) * wys / 2, 63 * math.sqrt(3) / 8)


@sprawdza("2026-czerwiec#13.1", "2026-czerwiec#13.2")
def _():
    pole = lambda a: (1 / 2) * ((a - 2) / a) * (2 - a)
    for a in (-0.1, -1, -2, -7):
        bliskie(pole(a), (-a * a + 4 * a - 4) / (2 * a))
    a, p = minimum(pole, -50, -0.01)
    bliskie(a, -2, 1e-4)
    bliskie(p, 4)


@sprawdza("stara-2026-czerwiec#1")
def _():
    a1, q = (math.sqrt(3) + 1) / 4, math.sqrt(3) - 1
    bliskie(a1 * q**3, 2 - math.sqrt(3))
    bliskie(sum(a1 * q**i for i in range(400)), (5 + 3 * math.sqrt(3)) / 4)


@sprawdza("stara-2026-czerwiec#2")
def _():
    d = lambda x: pochodna(lambda t: 3 * t**4 - 4 * t**3 - 7, x)
    assert d(-0.1) < 0 and d(0.1) < 0 and d(0.9) < 0 and d(1.1) > 0 and d(-1) < 0


@sprawdza("stara-2026-czerwiec#3")
def _():
    a, b = 1 / math.log(5, 6), 1 / math.log(7, 8)
    bliskie(math.sqrt(25**a + 49**b), 10)


@sprawdza("stara-2026-czerwiec#4")
def _():
    bliskie(max(math.sin(i / 1000) ** 4 + math.cos(i / 1000) ** 4 for i in range(7000)), 1)


@sprawdza("stara-2026-czerwiec#5")
def _():
    f = lambda x: (x**5 - 2 * x**4 + x * x - 3 * x + 2) / (x**3 - 2 * x * x + 3 * x - 6)
    bliskie((f(2 + 1e-6) + f(2 - 1e-6)) / 2, 17 / 7, 1e-6)
