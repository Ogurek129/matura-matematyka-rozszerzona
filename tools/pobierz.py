"""Pobiera listę i PDF-y arkuszy (matematyka rozszerzona od 2005) z arkusze.pl.

Użycie: python -I tools/pobierz.py <katalog_na_pdf>
Zapisuje <katalog>/indeks.json: strona -> lista pobranych plików.
"""
import json, os, re, sys, urllib.parse, urllib.request

BASE = "https://arkusze.pl/"
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()


def main(out):
    os.makedirs(out, exist_ok=True)
    lista = get(BASE + "matematyka-matura-poziom-rozszerzony/").decode("utf-8", "ignore")
    strony = dict.fromkeys(re.findall(r'href="https://arkusze\.pl/(matura-[^"/]*matematyka[^"/]*rozszerzony[^"/]*)/"', lista))
    indeks = {}
    for slug in strony:
        rok = re.search(r"(20\d\d)", slug)
        if not rok or int(rok.group(1)) < 2005:
            continue
        try:
            html = get(BASE + slug + "/").decode("utf-8", "ignore")
        except Exception as e:
            print("BLAD", slug, e)
            indeks[slug] = []
            continue
        pliki = []
        for url in dict.fromkeys(re.findall(r'href="([^"]+\.pdf)"', html)):
            url = urllib.parse.urljoin(BASE, url)
            nazwa = os.path.basename(urllib.parse.urlparse(url).path)
            cel = os.path.join(out, nazwa)
            if not os.path.exists(cel):
                try:
                    dane = get(url)
                except Exception as e:
                    print("BLAD", url, e)
                    continue
                if not dane.startswith(b"%PDF"):
                    print("NIE-PDF", url)
                    continue
                with open(cel, "wb") as f:
                    f.write(dane)
            pliki.append({"plik": nazwa, "url": url})
        indeks[slug] = pliki
    with open(os.path.join(out, "indeks.json"), "w", encoding="utf-8") as f:
        json.dump(indeks, f, ensure_ascii=False, indent=1)
    print("arkuszy:", len(indeks), "plikow:", sum(map(len, indeks.values())),
          "bez plikow:", [s for s, p in indeks.items() if not p])


if __name__ == "__main__":
    main(sys.argv[1])
