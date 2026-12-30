from audyt import *

pi, sq = math.pi, math.sqrt


@sprawdza("2022-maj#1")
def _():
    bliskie(math.log(sq(27), 3) - math.log(sq(3), 27), 4 / 3)


@sprawdza("2022-maj#2")
def _():
    f = lambda x: (x**3 - 8) / (x - 2)
    bliskie(pochodna(f, 0.5), 3)


@sprawdza("2022-maj#3")
def _():
    beta = 2 * pi - math.acos(-1 / 3)  # cos(beta) = -1/3, beta w trzeciej cwiartce
    assert pi < beta < 1.5 * pi
    bliskie(math.sin(beta - pi / 3), (-2 * sq(2) + sq(3)) / 6)


@sprawdza("2022-maj#4")
def _():
    # symulacja dokladna: wszystkie mozliwe zdarzenia
    p = 0
    for moneta in (0, 1):
        urna = ["b"] + ["c"] * 6 if moneta == 1 else ["b"] * 4 + ["c"] * 3
        p += 0.5 * sum(1 for k in urna if k == "b") / len(urna)
    bliskie(p, 5 / 14)


@sprawdza("2022-maj#5")
def _():
    # granica numerycznie dla p = 7/17 i rozwiniecie dziesietne
    p = 7 / 17
    n = 10**6
    an = ((7 * p - 1) * n**3 + 5 * p * n - 3) / ((p + 1) * n**3 + n**2 + p)
    bliskie(an, 4 / 3, 1e-5)
    cyfry = f"{p:.15f}".split(".")[1][:3]
    assert cyfry == "411", cyfry


@sprawdza("2022-maj#6")
def _():
    # brute force po siatce: nierownosc dla 2x > y
    for i in range(-40, 41):
        for j in range(-40, 41):
            x, y = i / 4, j / 4
            if 2 * x > y:
                assert 7 * x**3 + 4 * x * x * y >= y**3 + 2 * x * y * y - x**3 - 1e-9, (x, y)
    # tozsamosc rozkladu
    for x, y in [(0.3, -1.2), (2.0, 1.0), (-1.5, 0.7)]:
        bliskie(8 * x**3 + 4 * x * x * y - 2 * x * y * y - y**3, (2 * x - y) * (2 * x + y) ** 2, 1e-12)


@sprawdza("2022-maj#7")
def _():
    rozw = [x / 1000 for x in range(-30000, 30000) if abs(abs(x / 1000 - 3) - (2 * x / 1000 + 11)) < 1e-2]
    assert any(abs(r + 8 / 3) < 1e-2 for r in rozw), rozw
    f = lambda x: abs(x - 3) - (2 * x + 11)
    zz = zera(f, -50, 50)
    assert len(zz) == 1 and abs(zz[0] + 8 / 3) < 1e-6, zz


@sprawdza("2022-maj#8")
def _():
    # trapez: A=(0,0), B=(AB,0), D=(o,h), C=(o+CD,h), CD = AB-2; przekatne przecinaja sie w P
    import random as r

    d = math.dist
    def R3(X, Y, Z):
        a, b, c = d(X, Y), d(Y, Z), d(Z, X)
        area = abs((Y[0] - X[0]) * (Z[1] - X[1]) - (Y[1] - X[1]) * (Z[0] - X[0])) / 2
        return a * b * c / (4 * area)
    for _ in range(200):
        AB = r.uniform(5, 12)
        CD = AB - 2
        h = r.uniform(1, 6)
        o = r.uniform(-2, 2)
        A, B, D, C = (0.0, 0.0), (AB, 0.0), (o, h), (o + CD, h)
        k = CD / AB  # podobienstwo trojkatow CPD i APB
        # P = A + t(C-A) z |AP|/|AC| = AB/(AB+CD)
        t = AB / (AB + CD)
        P = (t * C[0], t * C[1])
        cos_t = ((D[0] - P[0]) * (C[0] - P[0]) + (D[1] - P[1]) * (C[1] - P[1])) / (d(D, P) * d(C, P))
        sin_t = math.sqrt(1 - cos_t * cos_t)
        # wzor z tresci: R_APB - R_CPD = 1/sin(theta)
        bliskie(R3(A, P, B) - R3(C, P, D), 1 / sin_t, 1e-7)
        # identyczność z tezy przy sin(theta) = 1/3 (cos = 2 sqrt2 / 3)
        lhs = d(D, P) ** 2 + d(C, P) ** 2 - d(C, D) ** 2
        bliskie(lhs, 2 * cos_t * d(D, P) * d(C, P), 1e-9)
    # przypadek z tresci: sin(theta) = 1/3
    bliskie(2 * (2 * sq(2) / 3), 4 * sq(2) / 3)
    bliskie(math.sqrt(1 - 1 / 9), 2 * sq(2) / 3)


@sprawdza("2022-maj#9")
def _():
    W = lambda x, m: 4 * x**3 - 6 * x * x - (5 * m + 1) * x - 2 * m
    # reszta przy x+2 rowna W(-2)
    bliskie(W(-2, 3), -30)
    m = 3
    # siatka: znak W(x) dla x w [-5, 5]
    for i in range(-5000, 5001):
        x = i / 1000
        ok = W(x, m) >= 0
        pred = (-1 <= x <= -0.5) or (x >= 3)
        assert ok == pred or abs(W(x, m)) < 1e-9, (x, W(x, m))


@sprawdza("2022-maj#10")
def _():
    # q z rownania a22 = 5/4 a23 + 1/5 a21
    f = lambda q: q - (5 / 4 * q * q + 1 / 5)
    # rownanie ma pierwiastek podwojony: minimum wartosci kwadratu = 0 w q = 0.4
    kw = lambda q: 25 * q * q - 20 * q + 4
    assert min(kw(0.4 + k * 1e-4) for k in range(-100, 101)) >= 0
    assert abs(kw(0.4)) < 1e-12
    q = 0.4
    bliskie(675 / (1 - q), 1125)
    a3 = 675 * q**2
    bliskie(a3, 108)
    r = (1125 / 25 - a3) / 9
    b1 = a3 - 3 * r
    bliskie(sum(b1 + i * r for i in range(25)), 1125)
    bliskie(b1, 129)


@sprawdza("2022-maj#11")
def _():
    f = lambda x: math.sin(x) + math.sin(2 * x) + math.sin(3 * x)
    zz = zera(f, 1e-9, pi - 1e-9, 20000)
    pred = [pi / 2, 2 * pi / 3]
    assert len(zz) == 2, zz
    for z, p in zip(zz, pred):
        bliskie(z, p, 1e-6)


@sprawdza("2022-maj#12")
def _():
    # brute force po m: pierwiastki, warunek, zbior rozwiazan
    ok = []
    for i in range(-3000, 3001):
        m = i / 500
        D = (m + 1) ** 2 - 4 * m
        if D <= 1e-12 or abs(m) < 1e-9:
            continue
        x1 = ((m + 1) + sq(D)) / 2
        x2 = ((m + 1) - sq(D)) / 2
        if abs(x1) < 1e-9 or abs(x2) < 1e-9:
            continue
        lhs = 1 / x1 + 1 / x2 + 2
        rhs = 1 / x1**2 + 1 / x2**2
        if abs(lhs - rhs) < 1e-7:
            ok.append(round(m, 3))
    assert ok == [-1.0, 0.5], ok


@sprawdza("2022-maj#13")
def _():
    # niezaleznie: dla h = sqrt(22) i losowego a szukamy b z pola 26,4; sprawdzamy sin(FAH) = 12/13
    import random as r

    def wektory(a, b, h):
        A = (0.0, 0.0, 0.0)
        F = (b, 0.0, h)
        H = (0.0, a, h)
        return A, F, H

    def pole(a, b, h):
        A, F, H = wektory(a, b, h)
        u = [F[i] - A[i] for i in range(3)]
        v = [H[i] - A[i] for i in range(3)]
        cr = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        return math.sqrt(sum(c * c for c in cr)) / 2

    h = sq(22)
    for _ in range(20):
        a = r.uniform(2, 10)
        zz = zera(lambda b: pole(a, b, h) - 26.4, 0.01, 60, 6000)
        for b in zz:
            A, F, H = wektory(a, b, h)
            u = [F[i] - A[i] for i in range(3)]
            v = [H[i] - A[i] for i in range(3)]
            cosang = sum(x * y for x, y in zip(u, v)) / (math.hypot(*u) * math.hypot(*v))
            sinang = math.sqrt(1 - cosang * cosang)
            if abs(sinang - 12 / 13) < 1e-9:
                bliskie(h, sq(22), 1e-12)
                return
    raise AssertionError("brak b dla h = sqrt(22)")


@sprawdza("2022-maj#14")
def _():
    A = (-3.0, 2.0)
    # brute force: C = (t, t-1), B = (s, s-1); |AC| = |BC| i pole = 15
    # szukamy po siatce t i s (krok 0.05 w zakresie -12..12 dla t), a s wyznaczamy z |BC| = |AC|
    wyniki = set()
    for it in range(-240, 241):
        t = it / 20
        C = (t, t - 1)
        for is_ in range(-240, 241):
            s = is_ / 20
            B = (s, s - 1)
            if abs(math.dist(A, C) - math.dist(B, C)) > 1e-9:
                continue
            area = abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])) / 2
            if abs(area - 15) < 1e-6:
                wyniki.add((round(B[0]), round(B[1]), round(C[0]), round(C[1])))
    assert wyniki == {(9, 8, 4, 3), (-1, -2, 4, 3), (1, 0, -4, -5), (-9, -10, -4, -5)}, wyniki


@sprawdza("2022-maj#15")
def _():
    # a) wzor pola z wysokosci: sprawdzenie numeryczne
    for b in [5.0, 6.0, 7.5]:
        a = 18 - 2 * b
        h = sq(b * b - (a / 2) ** 2)
        bliskie(a * h / 2, (18 - 2 * b) * sq(18 * b - 81) / 2)
    # b) dziedzina: trojkat istnieje dla b in (4.5, 9)
    for b in [4.4, 4.5, 9.0, 9.1]:
        a = 18 - 2 * b
        ok = a > 0 and 2 * b > a and b > 0 and 18 * b - 81 > 0
        assert ok == (4.5 < b < 9), b
    # c) maksimum: brute force po siatce
    best = max((((18 - 2 * b) * sq(18 * b - 81) / 2), b) for b in [4.5 + k * 1e-5 for k in range(1, 449000)])
    bliskie(best[1], 6, 1e-3)
    bliskie(best[0], 9 * sq(3), 1e-6)
