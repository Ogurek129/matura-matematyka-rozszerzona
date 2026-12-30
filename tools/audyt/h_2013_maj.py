from audyt import *

P = "2013-maj#"


@sprawdza(P + "1")
def _():
    for i in range(-3000, 3000):
        x = i / 150
        assert (abs(2 * x - 5) - abs(x + 4) <= 2 - 2 * x + 1e-9) == (x <= -7 + 1e-9 or -1 - 1e-9 <= x <= 11 / 3 + 1e-9), x


@sprawdza(P + "2")
def _():
    for a, b in ((9, 1), (8, 2), (7, 5)):
        c = (a + b) / 2
        bliskie(c * c - ((a - b) / 2) ** 2, a * b)


@sprawdza(P + "3")
def _():
    n = sum(1 for i in range(100000, 1000000) if str(i).count("0") == 3 and str(i).count("5") == 1)
    assert n == 1920, n


@sprawdza(P + "4")
def _():
    z = zera(lambda x: math.cos(2 * x) + math.cos(x) + 1, 0, 2 * math.pi)
    takie_same(z, [math.pi / 2, 2 * math.pi / 3, 4 * math.pi / 3, 3 * math.pi / 2])


@sprawdza(P + "5")
def _():
    w = [(a, 11, 22 - a) for a in range(-200, 201) if 16 ** 2 == (a - 1) * (41 - a)]
    assert w == [(9, 11, 13), (33, 11, -11)], w


@sprawdza(P + "6")
def _():
    for i in range(-5000, 9000):
        m = i / 1000 + 0.00037
        ok = False
        if 4 - 4 * m > 0:
            x = m - 1 + math.sqrt(1 - m)
            y = m - 1 - math.sqrt(1 - m)
            ok = x * y <= 6 * m <= x * x + y * y
        assert ok == (0 <= m <= 3 - math.sqrt(7)), m


@sprawdza(P + "7")
def _():
    # punkty przeciecia prostej z okregiem r=25
    f = lambda x: (x - 3) ** 2 + ((3 * x - 36) / 4 - 12) ** 2 - 625
    a, b = zera(f, -100, 100)
    bliskie(math.hypot(b - a, 0.75 * (b - a)), 40, 1e-4)


@sprawdza(P + "8")
def _():
    W = lambda x: 4 * x ** 3 - 5 * x ** 2 - 23 * x + 6
    assert W(-1) == 20 and W(-2) == W(0.25) == W(3) == 0


@sprawdza(P + "9")
def _():
    A, B = (0, 0), (21, 0)
    x = (17 ** 2 - 10 ** 2 + 21 ** 2) / 42
    h = math.sqrt(17 ** 2 - x * x)
    bliskie(math.dist((9, 0), (x, h)), 10); bliskie(math.dist(B, (x, h)), 10)
    bliskie(21 * h / 2, 84)


@sprawdza(P + "10")
def _():
    for a, d in ((2, 1), (5, 3)):
        V = a ** 3 * d / (4 * math.sqrt(3 * a * a - 4 * d * d))
        H = V * 3 / (a * a * math.sqrt(3) / 4)
        m = a * math.sqrt(3) / 2
        bliskie(H * m / math.hypot(H, m), d)


@sprawdza(P + "11")
def _():
    n = sum(1 for k in itertools.product(range(1, 7), repeat=4) if math.prod(k) == 60)
    bliskie(n / 1296, 5 / 108)


@sprawdza(P + "12")
def _():
    for m in (0.5, 1.9, 2.1, 3):
        x1, x2 = -4 + 2 ** -m, -4 + 2 ** m
        bliskie(abs(math.log2(x1 + 4)), m); bliskie(abs(math.log2(x2 + 4)), m)
        assert (x1 * x2 < 0) == (m > 2)
