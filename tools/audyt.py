"""Audyt wyników: każdy wynik liczony drugi raz, inną metodą (brute force, numerycznie).

python -X utf8 tools/audyt.py
Zadania na dowodzenie: sprawdzamy tezę na wielu losowych przykładach (to kontrola, nie dowód).
"""
import itertools, math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "audyt"))
random.seed(1)
SPRAWDZENIA = {}  # "idArkusza#nr" -> funkcja


def sprawdza(*klucze):
    def dekorator(f):
        for k in klucze:
            SPRAWDZENIA[k] = f
        return f
    return dekorator


def bliskie(a, b, tol=1e-6):
    assert abs(a - b) <= tol * max(1, abs(b)), (a, b)


def zera(f, a, b, n=20000):
    """Miejsca zerowe funkcji ciągłej w (a, b): zmiany znaku na siatce + bisekcja."""
    wynik, h = [], (b - a) / n
    for i in range(n):
        x, y = a + i * h, a + (i + 1) * h
        fx, fy = f(x), f(y)
        if fx == 0:
            wynik.append(x)
        elif fx * fy < 0:
            for _ in range(100):
                s = (x + y) / 2
                x, y = (x, s) if f(x) * f(s) <= 0 else (s, y)
            wynik.append(x)
    return wynik


def pochodna(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def minimum(f, a, b):
    for _ in range(200):
        s, t = a + (b - a) / 3, b - (b - a) / 3
        a, b = (a, t) if f(s) < f(t) else (s, b)
    return a, f(a)


def takie_same(liczby, wzorzec, tol=1e-6):
    assert len(liczby) == len(wzorzec), (liczby, wzorzec)
    for a, b in zip(sorted(liczby), sorted(wzorzec)):
        bliskie(a, b, tol)


def main():
    import importlib, json, glob
    katalog = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audyt")
    for plik in sorted(glob.glob(os.path.join(katalog, "*.py"))):
        importlib.import_module(os.path.basename(plik)[:-3])
    bledy = []
    for k, f in SPRAWDZENIA.items():
        try:
            f()
        except Exception as e:
            bledy.append(f"{k}: {type(e).__name__} {e}")
    # które rozwiązania nie mają sprawdzenia
    zrodla = os.path.join(katalog, "..", "..", "rozwiazania")
    bez = []
    for plik in sorted(glob.glob(os.path.join(zrodla, "*.txt"))):
        ident = os.path.basename(plik)[:-4]
        for linia in open(plik, encoding="utf-8"):
            if linia.startswith("=== "):
                czesci = linia[4:].split()
                refs = [r.lstrip("@") for r in czesci[1].split("+")] if len(czesci) > 1 else [f"{ident}#{czesci[0]}"]
                bez += [r for r in refs if r not in SPRAWDZENIA]
    print(f"sprawdzonych wyników: {len(SPRAWDZENIA) - len(bledy)}, błędnych: {len(bledy)}, bez sprawdzenia: {len(set(bez))}")
    for b in bledy:
        print("BŁĄD", b)
    if bez:
        print("bez sprawdzenia:", " ".join(sorted(set(bez))))
    sys.exit(1 if bledy or bez else 0)


if __name__ == "__main__":
    sys.modules["audyt"] = sys.modules["__main__"]
    main()
