from audyt import *

pi, sq = math.pi, math.sqrt


@sprawdza("teoria#liczby")
def _():
    bliskie(1 / (sq(5) - 2), sq(5) + 2)
    bliskie(math.log2(12) - math.log2(3), 2)
    bliskie(sum(1 / (k * (k + 1)) for k in range(1, 100)), 99 / 100)


@sprawdza("teoria#rownania")
def _():
    takie_same(zera(lambda x: x ** 3 - 2 * x * x - x + 2, -5.0137, 5), [-1, 1, 2])
    takie_same(zera(lambda x: 3 * x * x - 5 * x + 2, -5.0137, 5), [2 / 3, 1])
    for i in range(-500, 1100):
        x = i / 100
        assert (abs(x - 1) + abs(x - 5) <= 6 + 1e-9) == (-1e-9 <= x <= 6 + 1e-9), x
    for m in (-1, 0.5, 3.9, 4.5):
        d = 16 - 4 * m
        assert (d > 0 and (4 - sq(d)) / 2 > 0) == (0 < m < 4)


@sprawdza("teoria#funkcje")
def _():
    w = [(i / 100) ** 2 - 6 * (i / 100) + 11 for i in range(401)]
    bliskie(min(w), 2)
    bliskie(max(w), 11)
    bliskie((2 * 10 + 1) / 7, 2 + 7 / 7)


@sprawdza("teoria#ciagi")
def _():
    assert 8 * 8 == 4 * 16
    bliskie(sum(27 / 100 ** i for i in range(1, 20)), 3 / 11)


@sprawdza("teoria#tryg")
def _():
    takie_same(zera(lambda x: 2 * math.sin(x) + 1 if False else math.sin(x) - 0.5, 0.0013, 2 * pi), [pi / 6, 5 * pi / 6])
    bliskie(2 * math.sin(3 * pi / 2) ** 2 + math.sin(3 * pi / 2) - 1, 0)
    for x in (0.2, 1.7, 4.4):
        bliskie(math.sin(x) + sq(3) * math.cos(x), 2 * math.sin(x + pi / 3))


@sprawdza("teoria#plan")
def _():
    bliskie(sq(9 + 25 - 30 * math.cos(2 * pi / 3)), 7)


@sprawdza("teoria#analityczna")
def _():
    for x, y in ((8, -2), (3, 3), (-2, -2)):
        assert x * x + y * y - 6 * x + 4 * y - 12 == 0
    assert abs(4 * 3 - 0 * 1) / 2 == 6


@sprawdza("teoria#stereo")
def _():
    assert sq(9 + 16 + 144) == 13


@sprawdza("teoria#komb")
def _():
    assert math.comb(10, 3) == 120 and math.perm(10, 3) == 720
    n = sum(1 for p in itertools.product(range(1, 7), repeat=3) if 6 in p)
    bliskie(n / 216, 91 / 216)


@sprawdza("teoria#analiza")
def _():
    x, v = minimum(lambda x: -x * (10 - x), 0, 10)
    bliskie(x, 5, 1e-4)
    bliskie(-v, 25)
    x, v = minimum(lambda x: x + 9 / x, 0.5, 20)
    bliskie(v, 6)
