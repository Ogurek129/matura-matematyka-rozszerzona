from audyt import *

pi = math.pi


@sprawdza("2025-maj#1")
def _():
    bliskie(10000 * 1.25**2, 15625)


@sprawdza("2025-maj#2")
def _():
    for _i in range(100000):
        a, b = random.uniform(0.01, 30), random.uniform(0.01, 30)
        assert (a + 2 * b) ** 3 >= 8 * a * a * b + 16 * a * b * b - 1e-6


@sprawdza("2025-maj#3")
def _():
    s = (math.sqrt(3) - 1) / 2
    takie_same(zera(lambda x: math.sin(pi / 3 - x) / math.sin(x) - s, 0.01, 1.04), [pi / 4], 1e-9)


@sprawdza("2025-maj#4")
def _():
    B = [w for w in itertools.product(range(1, 7), repeat=4) if w.count(5) == 2]
    bliskie(sum(6 in w for w in B) / len(B), 9 / 25)


@sprawdza("2025-maj#5")
def _():
    for i in range(-30000, 30001):
        x = i / 1000
        assert (abs(x - 2) - 2 * abs(x + 3) < -2 - 1e-12) == (x < -10 or x > -2 / 3), x


@sprawdza("2025-maj#6")
def _():
    for q, S in ((1 / 3, 27), (-1 / 3, 13.5)):
        a = [18 * q**i for i in range(200)]
        bliskie(a[0] + a[2], 20)
        bliskie(a[0] ** 2 + a[2] ** 2, 328)
        bliskie(sum(a), S)


@sprawdza("2025-maj#7")
def _():
    a, b = 5, 1
    bliskie((b + (a + b) / 2) / (a + (a + b) / 2), 0.5)


@sprawdza("2025-maj#8")
def _():
    A, B, M = (3.2, -2.6), (-1, -2), (0.4, -2.2)
    for P in (A, B):
        bliskie((P[0] - 1) ** 2 + (P[1] + 3) ** 2, 5)
        bliskie((P[0] - 2) ** 2 + (P[1] - 4) ** 2, 45)
    for i in (0, 1):
        bliskie(M[i] - A[i], -2 * (M[i] - B[i]))


@sprawdza("2025-maj#9")
def _():
    f = lambda x: 3 * math.cos(x) ** 2 + math.sqrt(3) * math.sin(2 * x) - 3 * math.sin(x) ** 2
    takie_same(zera(f, -pi, pi), [-2 * pi / 3, -pi / 6, pi / 3, 5 * pi / 6])


@sprawdza("2025-maj#10")
def _():
    a, h = 3 * math.sqrt(34), 4 * math.sqrt(34)
    S, B, C, D = (0, 0, h), (a, 0, 0), (a, a, 0), (0, a, 0)

    def wektorowy(u, v):
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

    minus = lambda p, q: tuple(x - y for x, y in zip(p, q))
    n1, n2 = wektorowy(minus(B, S), minus(C, S)), wektorowy(minus(C, S), minus(D, S))
    il = lambda u, v: sum(x * y for x, y in zip(u, v))
    bliskie(abs(il(n1, n2)) / math.sqrt(il(n1, n1) * il(n2, n2)), 9 / 25)
    A = (0, 0, 0)
    pole = sum(math.sqrt(il(w, w)) / 2 for w in (wektorowy(minus(P, S), minus(Q, S)) for P, Q in ((A, B), (B, C), (C, D), (D, A))))
    bliskie(pole, 918)


@sprawdza("2025-maj#11")
def _():
    for i in range(-12000, 12001):
        m = i / 1000
        if m in (2, -3, 1, 1.5, -8):
            continue
        a, b, c = 2 - m, -2 * (2 * m + 1), m + 8
        d = b * b - 4 * a * c
        dobre = d > 0 and c / a > 0 and d / a**2 <= 180 + 1e-9
        assert dobre == (-8 < m < -3 or 1 < m <= 1.5), m


@sprawdza("2025-maj#12.1")
def _():
    for h in (6, 8.66, 20):
        r = zera(lambda r: r * h / math.hypot(r, h) - 5, 0.01, 10000, 200000)[0]
        bliskie(pi * r * r * h / 3, pi / 3 * 25 * h**3 / (h * h - 25))


@sprawdza("2025-maj#12.2")
def _():
    h, v = minimum(lambda h: pi / 3 * 25 * h**3 / (h * h - 25), 5.01, 100)
    bliskie(h, 5 * math.sqrt(3), 1e-5)
    bliskie(v, 125 * math.sqrt(3) * pi / 2)


@sprawdza("2025-czerwiec#1")
def _():
    P = sum(math.comb(10, k) * 0.02**k * 0.98 ** (10 - k) for k in (0, 1))
    assert round(P, 3) == 0.984


@sprawdza("2025-czerwiec#2")
def _():
    a, b = math.log(14, 2), math.log(27, math.sqrt(2))
    bliskie(math.log(54, 7), (b + 2) / (2 * a - 2))


@sprawdza("2025-czerwiec#3")
def _():
    n = 0
    for x in range(100000, 1000000):
        p = 1
        for c in str(x):
            p *= int(c)
        n += p < 5 and p % 2 == 0
    assert n == 368586


@sprawdza("2025-czerwiec#4")
def _():
    a = 1.0
    for x in (0.1, 0.3, 0.5):
        N, M = (0, a - 2 * x), (x, a)
        L = (2 * a, x / 2)
        K = (2 * a - x / 4, 0)
        il = lambda u, v: u[0] * v[0] + u[1] * v[1]
        wek = lambda p, q: (q[0] - p[0], q[1] - p[1])
        bliskie(il(wek(M, N), wek(M, L)), 0)
        bliskie(il(wek(L, M), wek(L, K)), 0)
        bliskie((L[1] - M[1]) / (L[0] - M[0]), -0.5)
        bliskie((x * 2 * x / 2) / ((2 * a - K[0]) * L[1] / 2), 16)


@sprawdza("2025-czerwiec#5")
def _():
    f = lambda m: m * ((-2 * m) ** 2 - 2 * (2 * m - 1)) - 3 * m * (2 * m - 1) - 2
    takie_same(zera(f, -20, 20), [2])


@sprawdza("2025-czerwiec#6")
def _():
    f = lambda x: math.cos(2 * x) + 2 * math.cos(3 * x) ** 2 + math.cos(4 * x)
    pkt = [pi / 6, pi / 4, pi / 2, 3 * pi / 4, 5 * pi / 6]
    for p in pkt:
        bliskie(f(p), 0, 1e-9)
    g = 0
    siatka = [f(i * pi / 200000) for i in range(200001)]
    # π/2 to pierwiastek podwójny (bez zmiany znaku), więc liczymy punkty, gdzie |f| spada do zera
    for i in range(1, 200000):
        g += abs(siatka[i]) < 1e-3 and abs(siatka[i]) <= abs(siatka[i - 1]) and abs(siatka[i]) < abs(siatka[i + 1])
    assert g == len(pkt), g


@sprawdza("2025-czerwiec#7")
def _():
    boki = (3, 3, 5, 8)
    R = 7 * math.sqrt(3) / 3
    # środek leży poza czworokątem (po drugiej stronie boku 8): kąt środkowy boku 8 = suma pozostałych
    *male, duzy = [2 * math.asin(b / (2 * R)) for b in boki]
    bliskie(sum(male), duzy)


@sprawdza("2025-czerwiec#8")
def _():
    f = lambda x: x**3 + 3 * x * x + 3 * x + 2
    bliskie(f(-2), 0)
    k = pochodna(f, -2)
    bliskie(k * (1 + 2), 9)
    bliskie(f(1), 9)


@sprawdza("2025-czerwiec#9")
def _():
    a = lambda n: 15 + (n - 6) * 4
    assert a(15) == a(3) * (a(8) - 6)
    bliskie(sum(a(11) * (a(6) / a(11)) ** i for i in range(300)), 245 / 4)


@sprawdza("2025-czerwiec#10")
def _():
    a, b = 2 * math.sqrt(21), 14
    R = a / math.sqrt(3)
    H = math.sqrt(b * b - R * R)
    A, B, C = [(R * math.cos(k * 2 * pi / 3), R * math.sin(k * 2 * pi / 3), 0) for k in range(3)]
    D = (0, 0, H)
    E = tuple(c + 3 / 14 * (d - c) for c, d in zip(C, D))
    for P in (A, B):
        bliskie(sum((e - p) * (d - c) for e, p, d, c in zip(E, P, D, C)), 0, 1e-9)

    def pole(P, Q, S):
        u, v = [q - p for p, q in zip(P, Q)], [s - p for p, s in zip(P, S)]
        return math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) / 2

    bliskie(sum(pole(*s) for s in ((A, B, C), (A, B, D), (B, C, D), (C, A, D))) / pole(A, B, C), 6)


@sprawdza("2025-czerwiec#11")
def _():
    S, r = (-1, -2), math.sqrt(5)
    bliskie(math.hypot(*S), r)
    bliskie(abs(S[0] + 2 * S[1] + 10) / math.sqrt(5), r)
    bliskie(abs(2 * S[0] + S[1] - 1) / math.sqrt(5), r)


@sprawdza("2025-czerwiec#12.1")
def _():
    for a in (1, 3, 6):
        H = (24 * math.sqrt(3) - a * a * math.sqrt(3) / 2) / (3 * a)
        bliskie(a * a * math.sqrt(3) / 4 * H, 6 * a - a**3 / 8)


@sprawdza("2025-czerwiec#12.2")
def _():
    a, v = minimum(lambda a: -(6 * a - a**3 / 8), 0.01, 6.9)
    bliskie(a, 4, 1e-5)
    bliskie(-v, 16)
