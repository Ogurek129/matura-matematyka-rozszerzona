"""Buduje data/index.js z indeksu PDF-ów, numerów zadań i klasyfikacji.

Użycie: python -I tools/buduj.py <katalog_z_pdf>   (potrzebny pdftotext)
Treści i rozwiązania leżą w data/<id>.js i są tu tylko liczone.
"""
import json, os, re, subprocess, sys

TU = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(TU, "..", "data")

TYPY = {}
for dzial, typy in {
    "Liczby, wyrażenia, logarytmy": "La=Logarytmy i potęgi|Ld=Dowody: podzielność i liczby całkowite|Ln=Dowody nierówności i równości algebraicznych|Lw=Przekształcanie wyrażeń|Lz=Indukcja i logika",
    "Równania i nierówności": "Rm=Wartość bezwzględna|Rp=Równanie kwadratowe z parametrem|Rw=Wielomiany|Rf=Nierówności wymierne i inne|Ru=Układy równań i równania z parametrem",
    "Funkcje": "Fw=Własności i wykresy funkcji|Fk=Funkcja kwadratowa|Fl=Funkcja wykładnicza i logarytmiczna|Fp=Liczba rozwiązań w zależności od parametru",
    "Ciągi": "Cm=Ciąg arytmetyczny i geometryczny razem|Ca=Ciąg arytmetyczny|Cg=Ciąg geometryczny|Cs=Szereg geometryczny|Cr=Ciągi określone wzorem lub rekurencyjnie",
    "Trygonometria": "Tr=Równania trygonometryczne|Tn=Nierówności trygonometryczne|Tt=Tożsamości i wartości funkcji trygonometrycznych",
    "Planimetria": "Pd=Dowód geometryczny|Pt=Trójkąty: twierdzenie sinusów i cosinusów, pola|Po=Okręgi wpisane, opisane i styczne|Pc=Czworokąty i podobieństwo",
    "Geometria analityczna": "Go=Okrąg w układzie współrzędnych|Gp=Proste, punkty i figury w układzie|Gw=Wektory i przekształcenia",
    "Stereometria": "So=Ostrosłupy|Sg=Graniastosłupy|Sp=Przekroje brył|Sb=Bryły obrotowe",
    "Kombinatoryka i prawdopodobieństwo": "Kk=Kombinatoryka: ile jest liczb lub układów|Kp=Prawdopodobieństwo klasyczne|Kw=Prawdopodobieństwo warunkowe i całkowite|Kb=Schemat Bernoulliego|Ks=Statystyka",
    "Analiza: granice i pochodne": "Ag=Granice|Ap=Pochodna i styczna|Ao=Zadanie optymalizacyjne",
}.items():
    for para in typy.split("|"):
        kod, nazwa = para.split("=")
        TYPY[kod] = (dzial, nazwa)

MIESIACE = {"styczen": "styczeń", "luty": "luty", "marzec": "marzec", "marzec-2": "marzec (zestaw 2)", "kwiecien": "kwiecień",
            "maj": "maj", "czerwiec": "czerwiec", "lipiec": "lipiec", "sierpien": "sierpień", "padziernik": "październik",
            "listopad": "listopad", "grudzien": "grudzień"}


def opis(slug):
    rdzen = slug.replace("-poziom-rozszerzony", "").replace("matura-", "").replace("matematyka-", "")
    rok = int(re.search(r"20\d\d", rdzen).group())
    stara = rdzen.startswith("stara")
    miesiac = next((v for k, v in sorted(MIESIACE.items(), key=lambda kv: -len(kv[0])) if re.search(rf"(^|-){k}($|-)", rdzen)), "")
    if "przykladowy" in rdzen:
        nazwa = f"Arkusz przykładowy CKE {rok}"
    elif "probna" in rdzen:
        kto = " Politechniki Łódzkiej" if "politechnika" in rdzen else " Nowej Ery" if "nowa-era" in rdzen else ""
        nazwa = f"Próbna{kto} {miesiac} {rok}".replace("  ", " ")
    elif "poprawkowa" in rdzen:
        nazwa = f"Poprawkowa {miesiac} {rok}"
    else:
        nazwa = f"Matura {miesiac} {rok}"
    if stara:
        nazwa += " (poprzednia formuła)"
        formula = "2015" if rok >= 2023 else "2005"
    elif rok >= 2023 or rdzen == "probna-2022-grudzien":
        formula = "2023"
    elif rok >= 2015 or rdzen == "probna-2014-grudzien":
        formula = "2015"
    else:
        formula = "2005"
    return rdzen, rok, nazwa, formula


def zadania(pdf):
    """Zwraca [(nr, punkty)] z arkusza, bez nagłówków wiązek (np. 12 nad 12.1 i 12.2)."""
    t = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout.decode("utf-8", "ignore")
    c = re.split(r"(?:(?m:^)\s*Zadani?e\s+(\d+(?:\.\d)?)\s*\.?|Zadani?e\s+(\d+(?:\.\d)?)\s*\.(?=\s*\())", t)
    c = [x for x in c if x is not None]
    zad = {}
    for nr, body in zip(c[1::2], c[2::2]):
        pkt = re.search(r"\(\s*(?:0\s*[–-]\s*)?(\d+)\s*(?:pkt)?\.?\s*\)", body[:60])
        zad.setdefault(nr, int(pkt.group(1)) if pkt else None)
    wiazki = {n.split(".")[0] for n in zad if "." in n}
    return sorted(((n, p) for n, p in zad.items() if n not in wiazki), key=lambda x: [int(i) for i in x[0].split(".")])


ZRODLA = os.path.join(TU, "..", "rozwiazania")


def rozwiazania(ident):
    """rozwiazania/<id>.txt: bloki '=== nr', treść, '--- rozw', rozwiązanie; albo '=== nr @id#nr[+id#nr]'."""
    plik = os.path.join(ZRODLA, ident + ".txt")
    if not os.path.exists(plik):
        return {}
    wynik = {}
    bloki = re.split(r"(?m)^=== (.+)$", open(plik, encoding="utf-8").read())
    for naglowek, tekst in zip(bloki[1::2], bloki[2::2]):
        nr, _, odsylacz = naglowek.strip().partition(" @")
        if odsylacz:
            czesci = []
            for cel in odsylacz.split("+"):
                zrodlo, numer = cel.split("#")
                czesci.append(rozwiazania(zrodlo)[numer])
            wynik[nr] = {p: "\n".join(c[p] for c in czesci) for p in ("tresc", "rozw")}
        else:
            tresc, _, rozw = tekst.partition("\n--- rozw\n")
            wynik[nr] = {"tresc": tresc.strip(), "rozw": rozw.strip()}
    return wynik


def zapisz_js(nazwa, dane):
    """Dane jako skrypt, nie JSON: fetch nie działa, gdy index.html jest otwarty z dysku."""
    with open(os.path.join(DATA, nazwa + ".js"), "w", encoding="utf-8") as f:
        f.write(f"DANE[{json.dumps(nazwa)}]=")
        json.dump(dane, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")


def main(katalog):
    ix = json.load(open(os.path.join(katalog, "indeks.json"), encoding="utf-8"))
    kody = {}
    for linia in open(os.path.join(TU, "klasyfikacja.txt"), encoding="utf-8"):
        if linia.strip() and not linia.startswith("#"):
            i, reszta = linia.split(":")
            kody[int(i)] = reszta.split()
    wynik, bledy = [], []
    for i, (slug, pliki) in enumerate(ix.items()):
        if not pliki:
            continue
        ident, rok, nazwa, formula = opis(slug)
        lista = zadania(os.path.join(katalog, pliki[0]["plik"])) if i in kody else []
        if i in kody and len(lista) != len(kody[i]):
            bledy.append(f"{i} {ident}: zadań {len(lista)}, kodów {len(kody[i])}: {[n for n, _ in lista]}")
        rozw = rozwiazania(ident)
        if rozw:
            os.makedirs(DATA, exist_ok=True)
            zapisz_js(ident, rozw)
        wynik.append({
            "id": ident, "rok": rok, "nazwa": nazwa, "formula": formula,
            "pdf": [{"nazwa": "Arkusz PDF" if j == 0 else "Odpowiedzi PDF", "url": p["url"]} for j, p in enumerate(pliki)],
            "zadania": [{"nr": n, "pkt": p, "dzial": TYPY[k][0], "typ": TYPY[k][1]} for (n, p), k in zip(lista, kody.get(i, []))],
            "rozwiazane": len(rozw),
        })
    if bledy:
        sys.exit("\n".join(bledy))
    os.makedirs(DATA, exist_ok=True)
    zapisz_js("index", wynik)


if __name__ == "__main__":
    main(sys.argv[1])
