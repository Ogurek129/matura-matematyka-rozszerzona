from audyt import *
from a2023 import il, minus, pole_wielokata
from a2024 import siatka

pi, sq, s, c, comb = math.pi, math.sqrt, math.sin, math.cos, math.comb
A = "stara-2020-czerwiec#"
B = "stara-2019-maj#"
C = "stara-2018-maj#"
D = "stara-2017-maj#"
E = "stara-2016-maj#"
F = "stara-2015-maj#"


def pierwiastki(a, b, cc):
    d = b * b - 4 * a * cc
    return [(-b - sq(d)) / (2 * a), (-b + sq(d)) / (2 * a)] if d > 0 else []


def kostki(n):
    return itertools.product(range(1, 7), repeat=n)


@sprawdza(A + "1")
def _():
    siatka(lambda x: x not in (0, 1) and 1 / (1 / x - 1) <= 1 + 1e-12,
           lambda x: x != 0 and (x <= 0.5 or x > 1), -5, 5, [0, 1], 2000)


@sprawdza(A + "2")
def _():
    def war(a):
        v = (a - 1) ** 2 - 4
        return v > 0 and 5 - v > 0

    siatka(war, lambda a: -2 < a < -1 or 3 < a < 4, -6, 6, [-2, -1, 3, 4], 2400)


@sprawdza(A + "3")
def _():
    for b in (0.3, 1.0, 7.0):
        takie_same([x for x in pierwiastki(1, 2, -4 * b * b - 4 * b) if x > 0], [2 * b])


@sprawdza(A + "4")
def _():
    Ap, Bp, Cp = (-4, 0), (4, 0), (0, sq(20))
    u = minus(Cp, Ap)
    t = il(minus((0, 0), Ap), u) / il(u, u)
    M = (Ap[0] + t * u[0], t * u[1])
    r = math.hypot(*M)
    K_y = Cp[1] * (1 - 2 / 6)
    bliskie(math.dist(Ap, Cp), 6)
    bliskie(K_y, r)
    bliskie(math.dist(Ap, M) / math.dist(M, Cp), 0.8)


@sprawdza(A + "5")
def _():
    a1, a2, a3 = 3, 1.5, 0.75
    bliskie(a1 + a2 + a3, 21 / 4)
    bliskie(a2**2, a1 * a3)
    r = a2 - a3
    bliskie(a1, a3 + 3 * r)


@sprawdza(A + "6")
def _():
    f = lambda x: 3 * c(2 * x) + 10 * c(x) ** 2 - 24 * s(x) + 3
    takie_same(zera(f, 0, 2 * pi), [pi / 6, 5 * pi / 6])


@sprawdza(A + "7")
def _():
    def g(m):
        x = pierwiastki(1, -(3 * m + 2), 2 * m * m + 7 * m - 15)
        return 2 * x[0] ** 2 + 5 * x[0] * x[1] + 2 * x[1] ** 2 - 2

    takie_same(zera(g, -6, 6, 1201), [-9 / 5, 1 / 4])


@sprawdza(A + "8")
def _():
    Ap, Bp, Cp = (-5 * sq(3), 0), (5 * sq(3), 0), (0, 5)
    P = (Bp[0] + 0.4 * (Cp[0] - Bp[0]), 0.4 * 5)
    bliskie(P[1] / math.dist(Ap, P), 1 / 7)


@sprawdza(A + "9")
def _():
    x = pierwiastki(2, -20 - 8 + 6, 100 - 60 + 8)
    S = (sum(x) / 2, 10 - sum(x) / 2)
    for t in (0.2, 2.5):
        p = (4 + sq(17) * c(t), 3 + sq(17) * s(t))
        q = (S[0] - 3 * (p[0] - S[0]), S[1] - 3 * (p[1] - S[1]))
        bliskie((q[0] - 10) ** 2 + (q[1] - 9) ** 2, 153)


@sprawdza(A + "10")
def _():
    x, v = minimum(lambda x: pole_wielokata([(0, 0), (2, 2 - x), (x, 2)]), 0, 2)
    bliskie(x, 1, 1e-5)
    bliskie(v, 1.5)


@sprawdza(A + "11")
def _():
    n = 0
    for poz1 in itertools.combinations(range(7), 3):
        reszta = [i for i in range(7) if i not in poz1]
        for poz2 in itertools.combinations(reszta, 2):
            inne = [i for i in reszta if i not in poz2]
            n += (7 if 0 in inne else 8) * 8
    assert n == 12960


@sprawdza(A + "12")
def _():
    # B=(0,0), ramię BC=16 pod 30°, AB+CD=26, AD=10
    Cp = (-16 * c(pi / 6), 16 * s(pi / 6))
    dx = sq(100 - 64)
    for znak in (1, -1):
        a = (26 - Cp[0] + znak * dx) / 2  # AB
        cd = 26 - a
        Ap, Dp = (-a, 0), (Cp[0] - cd, Cp[1])
        if abs(math.dist(Ap, Dp) - 10) < 1e-9:
            break
    bliskie(math.dist(Ap, Dp), 10)
    bliskie(pole_wielokata([Ap, (0, 0), Cp, Dp]) * 4 * 4.5 / 3, 624)


@sprawdza(B + "1")
def _():
    f = lambda x: abs(x + 2) / (x + 2) - x + 3 * abs(x - 1)
    w = [f(i / 1000) for i in range(-10000, 10000) if i != -2000]
    bliskie(min(w), 0)
    assert all(any(abs(v - y) < 0.01 for v in w) for y in (0.5, 5, 10, 11, 15, 30))


@sprawdza(B + "2")
def _():
    for _i in range(20000):
        x, y, a = sorted(random.uniform(0.1, 9) for _j in range(2)) + [random.uniform(0.1, 9)]
        assert (x + a) / (y + a) + y / x > 2


@sprawdza(B + "3")
def _():
    Ap, Bp, Cp = (-3, 0), (3, 0), (0, 4)
    for t in (0.2, 0.7):
        M = (Ap[0] + t * 3, t * 4)  # AM = t·AC
        N = (3 * t, 4 - 4 * t)  # CN = t·CB
        bliskie(abs(N[0] - M[0]), 3)


@sprawdza(B + "4")
def _():
    a, b, cc = 25, 10, 4
    assert b * b == a * cc and a + b + cc == 39 and (a + 1) - (b + 5) == (b + 5) - cc > 0


@sprawdza(B + "5")
def _():
    for a in (6 - 6 * sq(3), 6, 6 + 6 * sq(3)):
        d = math.dist((6, 4), (a, -2))
        assert abs(d - 12) < 1e-9 or abs(d - 6) < 1e-9


@sprawdza(B + "6")
def _():
    m = 1
    W = lambda x: 2 * x**3 + (m**3 + 2) * x * x - 11 * x - 2 * (2 * m + 1)
    assert W(2) == 0 and W(-1) == 6 and W(-0.5) == 0 and W(-3) == 0


@sprawdza(B + "7")
def _():
    pkt = [0, pi, 7 * pi / 6, 11 * pi / 6, 2 * pi]
    for p in pkt:
        bliskie(c(2 * p), s(p) + 1, 1e-9)
    assert len(zera(lambda x: c(2 * x) - s(x) - 1, 0.001, 2 * pi - 0.001)) == 3


@sprawdza(B + "8")
def _():
    Ap, Dp, Bp = (0, 0), (6, 0), (55, 0)
    x = (16**2 - 14**2 + 36) / 12
    Cp = (x, sq(256 - x * x))
    bliskie(math.dist(Cp, Dp), 14)
    bliskie(math.dist(Bp, Cp), 49)


@sprawdza(B + "9")
def _():
    def war(m):
        if 2 * m + 1 == 0:
            return False
        x = pierwiastki(2 * m + 1, m + 2, m - 3)
        return bool(x) and (x[0] - x[1]) ** 2 + 5 * x[0] * x[1] >= 1 - 1e-9

    siatka(war, lambda m: -4 / 7 < m <= 0 and m != -0.5, -3, 3, [-4 / 7, -0.5, 0], 1200)


@sprawdza(B + "10")
def _():
    w = list(itertools.product(range(9), repeat=3))
    bliskie(sum(len(set(x)) == 2 for x in w) / len(w), 8 / 27)


@sprawdza(B + "11")
def _():
    S = (0, 0, 12)
    w = [(-16, -9, 0), (16, -9, 0), (16, 9, 0), (-16, 9, 0)]

    def pole3(p, q):
        u, v = minus(p, S), minus(q, S)
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        return math.hypot(*n) / 2

    bliskie(math.atan(12 / 9) + math.atan(12 / 16), pi / 2)
    bliskie(576 + sum(pole3(w[i], w[(i + 1) % 4]) for i in range(4)), 1416)


@sprawdza(C + "1")
def _():
    takie_same([x for x in range(-50, 50) if 3 * abs(x + 2) == abs(x - 3) + 11], [-10, 2])
    assert len(zera(lambda x: 3 * abs(x + 2) - abs(x - 3) - 11 + 1e-9, -40, 40)) == 2


@sprawdza(C + "2")
def _():
    for a, b, cc in ((4, 11, 18), (18, 11, 4)):
        assert 3 * a + b + 3 * cc == 77 and a + cc == 2 * b and (b + 1) ** 2 == a * 2 * cc


@sprawdza(C + "3")
def _():
    Ap, Bp, Dp = (0, 0), (1, 0), (0.5, sq(3) / 2)
    # DC pod kątem 135° do DA, |BC| = 1
    kier = math.radians(240 + 135)
    t = max(x for x in pierwiastki(1, 2 * ((Dp[0] - 1) * c(kier) + Dp[1] * s(kier)),
                                   (Dp[0] - 1) ** 2 + Dp[1] ** 2 - 1) if x > 1e-9)
    Cp = (Dp[0] + t * c(kier), Dp[1] + t * s(kier))
    bliskie(pole_wielokata([Ap, Bp, Cp, Dp]), (sq(3) + 1) / 4)


@sprawdza(C + "4")
def _():
    p = list(itertools.permutations([1, 2, 3, 4, 5, 6, 7, 9]))
    bliskie(sum(all(a % 2 or b % 2 for a, b in zip(x, x[1:])) for x in p) / len(p), 5 / 14)


@sprawdza(C + "5")
def _():
    Ap, Bp, Cp = (0, 0), (10, 0), (7, 8)
    a, b, cc = math.dist(Bp, Cp), math.dist(Ap, Cp), 10
    I = tuple((a * Ap[i] + b * Bp[i] + cc * Cp[i]) / (a + b + cc) for i in range(2))

    def odbij(P, W):
        u = minus(I, W)
        t = il(minus(P, W), u) / il(u, u)
        return tuple(2 * (W[i] + t * u[i]) - P[i] for i in range(2))

    K = (cc * b / (a + b), 0)
    L = odbij(K, Ap)
    M = odbij(L, Cp)
    N = odbij(M, Bp)
    bliskie(N[1], 0, 1e-9)
    for X in (L, M, N):
        bliskie(math.dist(I, X), math.dist(I, K))


@sprawdza(C + "6")
def _():
    assert all((k**3 * m - k * m**3) % 6 == 0 for k in range(-30, 30) for m in range(-30, 30))


@sprawdza(C + "7")
def _():
    takie_same(zera(lambda x: 2 * c(x) ** 2 + 3 * s(x), -pi / 2, 3 * pi / 2), [-pi / 6, 7 * pi / 6])


@sprawdza(C + "8")
def _():
    W = lambda x: 5 * x**3 - 7 * x * x - 3 * x + 2
    r = [(1 - sq(5)) / 2, 0.4, (1 + sq(5)) / 2]
    takie_same(zera(W, -5, 5), r)
    assert W(0) > 0 and W(1) < 0 and W(3) > 0


@sprawdza(C + "9")
def _():
    def war(m):
        x = pierwiastki(1, m + 1, 1 - m * m)
        return bool(x) and x[0] ** 3 + x[1] ** 3 > -7 * x[0] * x[1]

    siatka(war, lambda m: m < -3 or 0.6 < m < 0.75, -8, 4, [-3, -1, 0.6, 0.75], 2400)


@sprawdza(C + "10")
def _():
    Ap, Bp, Cp = (7, -1), (-17 / 5, 31 / 5), (-3, -13 / 3)
    bliskie(math.dist(Ap, Cp), math.dist(Bp, Cp))
    for P, Q in ((Ap, Bp), (Bp, Cp), (Cp, Ap)):
        d = minus(Q, P)
        bliskie(abs(d[0] * -P[1] - d[1] * -P[0]) / math.hypot(*d), sq(10))


@sprawdza(C + "11")
def _():
    a, H = sq(32 / 3), 4 / 3
    R = a / sq(3)
    bliskie(math.hypot(R, H), 4 * sq(3) / 3)
    w = [(R * c(2 * pi * k / 3), R * s(2 * pi * k / 3), 0) for k in range(3)]
    S = (0, 0, H)
    M = tuple((w[0][i] + w[1][i]) / 2 for i in range(3))
    N = tuple((w[1][i] + w[2][i]) / 2 for i in range(3))
    bliskie(math.dist(S, M), math.dist(M, N))
    bliskie(sq(3) / 4 * a * a * H / 3, 32 * sq(3) / 27)


@sprawdza(D + "1")
def _():
    siatka(lambda x: abs(x - 1) + abs(x - 5) <= 10 - 2 * x, lambda x: x <= 3, -10, 10, [], 2000)


@sprawdza(D + "2")
def _():
    W = lambda x: 2 * x**3 - 5 * x * x - 13 * x + 30
    assert W(3) == 0 and W(-2) == 20 and W(2) == 0 and W(-2.5) == 0


@sprawdza(D + "3")
def _():
    def war(m):
        x = pierwiastki(4, -6 * m, (2 * m + 3) * (m - 3))
        return bool(x) and x[1] - x[0] > 1e-6 and (4 * (x[0] - x[1]) - 1) * (4 * (x[0] - x[1]) + 1) < 0

    siatka(war, lambda m: -6.5 < m < -5.5 and m != -6, -9, -3, [-6.5, -6, -5.5], 1200)


@sprawdza(D + "4")
def _():
    for a, b, cc in ((5, 9, 13), (15.5, 9, 2.5)):
        assert a + cc == 2 * b and a + b + cc == 27 and b * b == (a - 2) * (2 * cc + 1)


@sprawdza(D + "5")
def _():
    for _i in range(20000):
        x, y = random.uniform(-5, 5), random.uniform(-5, 5)
        assert x * x * y * y + 2 * x * x + 2 * y * y - 8 * x * y + 4 > 0


@sprawdza(D + "6")
def _():
    a, cc, b = 5.0, 7.0, 1.1
    Ap, Cp = (cc, 0), (a * c(b), a * s(b))
    u = (c(b / 2), s(b / 2))
    w = minus(Cp, Ap)
    t = (Ap[0] * w[1] - Ap[1] * w[0]) / (u[0] * w[1] - u[1] * w[0])
    bliskie(t, 2 * a * cc * c(b / 2) / (a + cc))


@sprawdza(D + "7")
def _():
    n = sum(x.count("9") == 2 and x.count("6") == 1 and sum(map(int, x)) == 30
            for x in map("".join, itertools.product("123456789", repeat=6)))
    assert n == 600


@sprawdza(D + "8")
def _():
    p = 0
    for k in [1, 1, 0, 0, 0]:
        pud = [1, 0, 0, 0, 0, k]
        p += sum(pud) / 6 / 5
    bliskie(p, 7 / 30)


@sprawdza(D + "9")
def _():
    a, l = 30, 39
    bliskie(sq(l * l - 15 * 15), 36)
    bliskie(15 * 36 / ((a + 2 * l) / 2), 10)
    bliskie(a * l * l / (4 * 15 * 36), 169 / 8)


@sprawdza(D + "10")
def _():
    h = 1.0
    a, b = h / math.tan(pi / 3), h / math.tan(pi / 4)
    u, v = (a, 0, h), (0, b, h)
    bliskie(il(u, v) / math.hypot(*u) / math.hypot(*v), sq(6) / 4)


@sprawdza(D + "11")
def _():
    S = (0, 1 / 3)
    bliskie(math.dist(S, (-5, 3)), 17 / 3)
    bliskie(math.dist(S, (0, 6)), 17 / 3)


@sprawdza(E + "1")
def _():
    a = math.log(4, 7)
    bliskie(math.log(49, sq(2)), 8 / a)


@sprawdza(E + "2")
def _():
    W = lambda x: 2 * x**3 - 4 * x * x - 22 * x + 24
    assert W(-3) == 0 and W(4) == 0
    siatka(lambda x: W(x) >= 0, lambda x: -3 <= x <= 1 or x >= 4, -8, 8, [], 1600)


@sprawdza(E + "3")
def _():
    f = lambda x: -2 * c(x) ** 2 + 3 * s(x) + 3
    for p in (7 * pi / 6, 3 * pi / 2, 11 * pi / 6):
        bliskie(f(p), 0, 1e-9)
    takie_same(zera(f, 0, 2 * pi), [7 * pi / 6, 3 * pi / 2, 11 * pi / 6])


@sprawdza(E + "4")
def _():
    for a, b, cc in ((2, 6, 8), (4, 4, 4)):
        assert 4 - a == b - 4 == cc - b and (a + b) ** 2 == a * 4 * cc


@sprawdza(E + "5")
def _():
    Ap, Bp, Cp = (-42, 0), (42, 0), (18, 32)
    bliskie(math.dist(Bp, Cp), 40)
    P = (0, 32 * 42 / 60)
    ob = 84 + 2 * math.dist(Ap, P)
    bliskie(2 * pole_wielokata([Ap, Bp, P]) / ob, 10.5)


@sprawdza(E + "6")
def _():
    Ap, Bp, Cp, M = (1, 1), (6, 2), (2.5, 5.5), (3, 3)
    for P, Q, R in ((Ap, Bp, Cp), (Bp, Cp, Ap), (Cp, Ap, Bp)):
        bliskie(il(minus(M, P), minus(R, Q)), 0)
    bliskie(pole_wielokata([Ap, Bp, Cp]), 10.5)


@sprawdza(E + "7")
def _():
    assert all(((6 * k + 1) ** 2 - (6 * l + 5) ** 2) % 24 == 0 for k in range(60) for l in range(60))


@sprawdza(E + "8")
def _():
    a, H = 10, 5
    n1 = (H, 0, a / 2)
    n2 = (0, H, a / 2)
    bliskie(-il(n1, n2) / math.hypot(*n1) / math.hypot(*n2), -0.5)
    bliskie(a * a * H / 3, 500 / 3)


@sprawdza(E + "9")
def _():
    R = 3.0
    r = R / 3
    M = (0, R - r)
    bliskie(math.dist(M, (R / 2, 0)), R / 2 + r)


@sprawdza(E + "10")
def _():
    k = list(itertools.combinations("b" * 9 + "c" * 9 + "z" * 2, 3))
    bliskie(sum(len(set(x)) < 3 for x in k) / len(k), 163 / 190)


@sprawdza(E + "11")
def _():
    assert sum(x.count(1) == 3 for x in itertools.product((1, 2, 3), repeat=10)) == 15360


@sprawdza(F + "1")
def _():
    for x, y in ((2, 7), (0.3, 5), (10, 0.2)):
        L = math.log(x * y, x) * math.log(y / x, y)
        bliskie(L, math.log(x * y, y) * math.log(y / x, x))


@sprawdza(F + "2")
def _():
    takie_same(zera(lambda x: x**3 - 12 * x * x + 47 * x - 60 + 0.0, 0.0031, 10), [3, 4, 5])
    m = 4
    assert 27 - 27 * m + (3 * m * m - 1) * 3 - 9 * m * m + 20 * m + 4 == 0


@sprawdza(F + "3")
def _():
    def war(m):
        a = m * m - m
        x = pierwiastki(a, -1, 1) if abs(a) > 1e-12 else []
        return bool(x) and 1 / sum(x) <= m / 3 + 1e-9 and m / 3 <= 1 / x[0] + 1 / x[1] + 1e-9

    g = (1 + sq(2)) / 2
    siatka(war, lambda m: 0 < m < 1 or 1 < m < g, -2, 4, [0, 1, g, (1 - sq(2)) / 2], 1200)


@sprawdza(F + "4")
def _():
    a, b, cc = -2, 3, 8
    assert b - a == cc - b and (b + 3) ** 2 == (a + 5) * (cc + 4) and cc + 4 == 4 * (a + 5)


@sprawdza(F + "5")
def _():
    takie_same(zera(lambda x: s(2 * x) ** 2 - 4 * s(x) ** 2 + 1, 0, 2 * pi), [pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4])


@sprawdza(F + "6")
def _():
    siatka(lambda x: abs(2 * x - 6) + abs(x + 7) >= 17 - 1e-9,
           lambda x: x <= -4 or x >= 16 / 3, -12, 12, [16 / 3], 2400)


@sprawdza(F + "7")
def _():
    takie_same(zera(lambda q: 1 + q * q - q - q**3, 0.01, 10), [1])


@sprawdza(F + "8")
def _():
    Ap, Cp, Dp = (0, 0), (2.5, 5 * sq(3) / 2), (2, 0)
    u, v = minus(Ap, Cp), minus(Dp, Cp)
    bliskie(abs(u[0] * v[1] - u[1] * v[0]) / il(u, v), sq(3) / 4)


@sprawdza(F + "9")
def _():
    for znak in (1, -1):
        cc = 7 + znak * 4 * sq(5)
        bliskie(abs(-4 - 3 + cc) / sq(5), 4)


@sprawdza(F + "10")
def _():
    a, al = 1.0, 0.5
    H = a / 2 * math.tan(2 * al)
    # przekrój: płaszczyzna przez AB (y=-a/2) pod kątem al; EF na ścianie CD
    y = minimum(lambda y: abs((y + a / 2) * math.tan(al) - H * (1 - 2 * y / a)), 0, a / 2)[0]
    z = (y + a / 2) * math.tan(al)
    EF = a * (1 - z / H)
    h = math.hypot(y + a / 2, z)
    bliskie((a + EF) / 2 * h, a * a * s(2 * al) ** 2 * c(al) / s(3 * al) ** 2, 1e-5)


@sprawdza(F + "11")
def _():
    n = sum(x.count(1) == 2 and x.count(6) == 3 and sum(x) % 2 == 0 for x in kostki(6))
    bliskie(n / 6**6, 5 / 1944)
