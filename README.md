# Matura z matematyki rozszerzonej

Arkusze od 2005 roku z podziałem na działy i typy zadań, rozwiązania krok po kroku i oznaczanie postępu.
Treści zadań: CKE (i autorzy arkuszy próbnych). Pliki PDF są linkowane z arkusze.pl.

## Dodawanie rozwiązań

1. Dopisz bloki do `rozwiazania/<id arkusza>.txt` (wzór: `rozwiazania/2026-maj.txt`). W LaTeX używaj `\lt` i `\gt` zamiast `<` i `>`.
2. `python -I -X utf8 tools/pobierz.py <katalog_na_pdf>` (tylko za pierwszym razem, potrzebny `pdftotext`).
3. `python -I -X utf8 tools/buduj.py <katalog_na_pdf>`
4. `node tools/test.js`
