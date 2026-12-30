// Generator zadań: każdy szablon losuje liczby i z nich składa treść, rozwiązanie i sprawdzenie.
// Czysta logika, bez DOM. Test (tysiące losowań na szablon): node tools/test.js
const SZABLONY = (() => {
  const R = String.raw;
  const los = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const niezero = (a, b) => los(a, b) || niezero(a, b);
  const wybierz = (t) => t[los(0, t.length - 1)];
  const nwd = (a, b) => (b ? nwd(b, a % b) : Math.abs(a));
  const ulamek = (l, m) => {
    const d = (nwd(l, m) || 1) * Math.sign(m);
    [l, m] = [l / d, m / d];
    return m === 1 ? `${l}` : `${l < 0 ? "-" : ""}\\frac{${Math.abs(l)}}{${m}}`;
  };
  // wyr([[1,"x^2"],[-3,"x"],[2,""]]) -> "x^2-3x+2"
  const wyr = (pary) => pary.filter(([c]) => c).map(([c, z], i) => {
    const znak = c < 0 ? "-" : i ? "+" : "";
    const w = Math.abs(c) === 1 && z ? "" : Math.abs(c);
    return `${znak}${w}${z}`;
  }).join("") || "0";
  const nawias = (x) => (x < 0 ? `(${x})` : `${x}`);
  const minus = (p) => wyr([[1, "x"], [-p, ""]]); // x - p
  const reg = (t) => `<div class="rule">${t}</div>`;
  const wyn = (t) => `<div class="wynik"><p><b>Odpowiedź:</b> ${t}</p></div>`;
  const bliskie = (a, b) => Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(b));
  const nPk = (n, k) => (k ? n * nPk(n - 1, k - 1) : 1);
  const LICZBY = "Liczby, wyrażenia, logarytmy", ROWN = "Równania i nierówności", FUN = "Funkcje", CIAGI = "Ciągi",
    TRYG = "Trygonometria", PLAN = "Planimetria", ANAL = "Geometria analityczna", STER = "Stereometria",
    KOMB = "Kombinatoryka i prawdopodobieństwo", GRAN = "Analiza: granice i pochodne";

  return [
    { dzial: LICZBY, typ: "Zamiana podstawy logarytmu", pkt: 2, gen() {
      const b = wybierz([3, 5, 7]), k = los(2, 7);
      return {
        tresc: R`<p>Niech \(a=\log_2 ${b}\). Wyraź \(\log_{${2 * b}} ${2 ** k * b}\) za pomocą \(a\).</p>`,
        rozw: reg(R`<p>Zmiana podstawy: \(\log_p q=\dfrac{\log_2 q}{\log_2 p}\). Logarytm iloczynu: \(\log_2(xy)=\log_2x+\log_2y\). Logarytm potęgi: \(\log_2 2^k=k\).</p>`)
          + R`<h4>Krok 1. Zmiana podstawy na 2</h4>\[\log_{${2 * b}}${2 ** k * b}=\frac{\log_2${2 ** k * b}}{\log_2${2 * b}}\]<h4>Krok 2. Rozkład na czynniki</h4><p>\(${2 ** k * b}=2^{${k}}\cdot${b}\) oraz \(${2 * b}=2\cdot${b}\).</p>\[\frac{\log_2 2^{${k}}+\log_2${b}}{\log_2 2+\log_2${b}}=\frac{${k}+a}{1+a}\]`
          + wyn(R`\(\dfrac{${k}+a}{1+a}\)`),
        spr: () => { const a = Math.log2(b); return bliskie(Math.log(2 ** k * b) / Math.log(2 * b), (k + a) / (1 + a)); },
      };
    } },
    { dzial: LICZBY, typ: "Dowód podzielności", pkt: 3, gen() {
      const a = los(2, 7), b = los(1, 9), w = 4 * a * b;
      return {
        tresc: R`<p>Wykaż, że dla każdej liczby całkowitej \(n\) liczba \((${a}n+${b})^2-(${a}n-${b})^2\) jest podzielna przez \(${w}\).</p>`,
        rozw: reg(R`<p>Wzór skróconego mnożenia: \(x^2-y^2=(x-y)(x+y)\). Liczba jest podzielna przez \(d\), gdy można ją zapisać jako \(d\cdot c\), gdzie \(c\) jest całkowite.</p>`)
          + R`<h4>Krok 1. Różnica kwadratów</h4>\[x=${a}n+${b},\quad y=${a}n-${b},\quad x-y=${2 * b},\quad x+y=${2 * a}n\]<h4>Krok 2. Iloczyn</h4>\[(x-y)(x+y)=${2 * b}\cdot${2 * a}n=${w}n\]<p>\(n\) jest całkowite, więc \(${w}n\) dzieli się przez \(${w}\).</p>`
          + wyn("co należało wykazać."),
        spr: () => [-7, -1, 0, 3, 12].every((n) => ((a * n + b) ** 2 - (a * n - b) ** 2) % w === 0),
      };
    } },
    { dzial: ROWN, typ: "Nierówność z dwiema wartościami bezwzględnymi", pkt: 3, gen() {
      const p = los(-8, 2), q = p + los(1, 7), t = los(1, 6), s = q - p + 2 * t;
      const lewa = R`|${minus(p)}|+|${minus(q)}|`;
      return {
        tresc: R`<p>Rozwiąż nierówność \(${lewa}\le ${s}\).</p>`,
        rozw: reg(R`<p>\(|w|=w\) dla \(w\ge0\) oraz \(|w|=-w\) dla \(w\lt0\). Miejsca zerowe wyrażeń pod modułami dzielą oś na przedziały, w każdym liczymy osobno, a na końcu sumujemy.</p>`)
          + R`<h4>Krok 1. \(x\lt ${p}\)</h4><p>Oba wyrażenia są ujemne: \(${wyr([[-2, "x"], [p + q, ""]])}\le ${s}\), stąd \(x\ge ${p - t}\). Zostaje \(\langle ${p - t},${p})\).</p><h4>Krok 2. \(${p}\le x\lt ${q}\)</h4><p>Pierwsze nieujemne, drugie ujemne: suma wynosi \(${q - p}\). Nierówność \(${q - p}\le ${s}\) jest prawdziwa, więc pasuje cały przedział.</p><h4>Krok 3. \(x\ge ${q}\)</h4><p>\(${wyr([[2, "x"], [-(p + q), ""]])}\le ${s}\), stąd \(x\le ${q + t}\). Zostaje \(\langle ${q},${q + t}\rangle\).</p>`
          + wyn(R`\(x\in\langle ${p - t},${q + t}\rangle\)`),
        spr: () => { const f = (x) => Math.abs(x - p) + Math.abs(x - q) <= s; return f(p - t) && f(q + t) && f((p + q) / 2) && !f(p - t - 0.01) && !f(q + t + 0.01); },
      };
    } },
    { dzial: ROWN, typ: "Równanie kwadratowe z parametrem", pkt: 4, gen() {
      const c = los(-3, 8), ok = (m) => m * m - m - c > 0;
      let m1;
      do m1 = los(-6, 7); while (!ok(m1));
      const S = 4 * m1 * m1 - 2 * m1 - 2 * c, m2 = 0.5 - m1, t2 = ulamek(1 - 2 * m1, 2);
      return {
        tresc: R`<p>Wyznacz wszystkie wartości \(m\), dla których równanie \(x^2-2mx+${wyr([[1, "m"], [c, ""]])}=0\) ma dwa różne pierwiastki spełniające \(x_1^2+x_2^2=${S}\).</p>`,
        rozw: reg(R`<p>Dwa różne pierwiastki: \(\Delta\gt0\). Wzory Viète'a: \(x_1+x_2=-\frac ba,\ x_1x_2=\frac ca\). Tożsamość: \(x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2\).</p>`)
          + R`<h4>Krok 1. Warunek na \(\Delta\)</h4>\[\Delta=4m^2-4(${wyr([[1, "m"], [c, ""]])})\gt0\iff ${wyr([[1, "m^2"], [-1, "m"], [-c, ""]])}\gt0\]<h4>Krok 2. Viète</h4>\[x_1^2+x_2^2=(2m)^2-2(${wyr([[1, "m"], [c, ""]])})=${wyr([[4, "m^2"], [-2, "m"], [-2 * c, ""]])}\]<h4>Krok 3. Równanie</h4>\[${wyr([[4, "m^2"], [-2, "m"], [-2 * c, ""]])}=${S}\]<p>Jego pierwiastki to \(m=${m1}\) oraz \(m=${t2}\) (suma \(\frac12\), więc drugi to \(\frac12\) minus pierwszy).</p><h4>Krok 4. Sprawdzenie \(\Delta\gt0\)</h4><p>Dla \(m=${m1}\): \(m^2-m-${nawias(c)}=${m1 * m1 - m1 - c}\gt0\), pasuje. Dla \(m=${t2}\): wartość wynosi \(${ulamek(Math.round(4 * (m2 * m2 - m2 - c)), 4)}\), ${ok(m2) ? "pasuje" : "nie pasuje, odrzucamy"}.</p>`
          + wyn(ok(m2) ? R`\(m\in\left\{${m1},\ ${t2}\right\}\)` : R`\(m=${m1}\)`),
        spr: () => [m1, ...(ok(m2) ? [m2] : [])].every((m) => { const d = 4 * (m * m - m - c); const a = m + Math.sqrt(d) / 2, b = m - Math.sqrt(d) / 2; return d > 0 && bliskie(a * a + b * b, S); }),
      };
    } },
    { dzial: FUN, typ: "Wartości skrajne funkcji kwadratowej w przedziale", pkt: 3, gen() {
      const a = niezero(-3, 3), p = los(-4, 4), q = los(-9, 9), u = p - los(0, 5), v = Math.max(u + 1, p + los(-1, 5));
      const f = (x) => a * (x - p) ** 2 + q, b = -2 * a * p, c = a * p * p + q;
      const xs = [u, v, ...(p > u && p < v ? [p] : [])], w = xs.map(f), mn = Math.min(...w), mx = Math.max(...w);
      const wzor = wyr([[a, "x^2"], [b, "x"], [c, ""]]);
      return {
        tresc: R`<p>Wyznacz najmniejszą i największą wartość funkcji \(f(x)=${wzor}\) w przedziale \(\langle ${u},${v}\rangle\).</p>`,
        rozw: reg(R`<p>Wierzchołek paraboli: \(p=-\dfrac{b}{2a}\). Funkcja kwadratowa w przedziale domkniętym przyjmuje wartości skrajne na końcach albo w wierzchołku, o ile wierzchołek leży w przedziale.</p>`)
          + R`<h4>Krok 1. Wierzchołek</h4>\[p=-\frac{${b}}{${2 * a}}=${p}\]<p>${p > u && p < v ? "Należy do wnętrza przedziału." : "Nie należy do wnętrza przedziału, liczymy tylko końce."}</p><h4>Krok 2. Wartości</h4><p>${xs.map((x) => R`\(f(${x})=${f(x)}\)`).join(", ")}.</p>`
          + wyn(R`najmniejsza \(${mn}\), największa \(${mx}\).`),
        spr: () => { let lo = Infinity, hi = -Infinity; for (let i = 0; i <= (v - u) * 2; i++) { const y = f(u + i / 2); lo = Math.min(lo, y); hi = Math.max(hi, y); } return bliskie(lo, mn) && bliskie(hi, mx) && [u, v, p].every((x) => bliskie(a * x * x + b * x + c, f(x))); },
      };
    } },
    { dzial: FUN, typ: "Funkcja homograficzna: wartości całkowite", pkt: 4, gen() {
      const a = niezero(-4, 4), c = niezero(-5, 5), k = wybierz([2, 3, 5, 7, 11, 13]), b = k - a * c;
      const xs = [c - k, c - 1, c + 1, c + k];
      return {
        tresc: R`<p>Dana jest funkcja \(f(x)=\dfrac{${wyr([[a, "x"], [b, ""]])}}{${minus(c)}}\). Podaj asymptoty jej wykresu i wszystkie liczby całkowite \(x\), dla których \(f(x)\) jest całkowita.</p>`,
        rozw: reg(R`<p>Postać \(f(x)=A+\dfrac{k}{x-c}\) ma asymptoty \(x=c\) (pionową) i \(y=A\) (poziomą). Gdy \(A\) jest całkowite, \(f(x)\) jest całkowita dokładnie wtedy, gdy \(x-c\) dzieli \(k\).</p>`)
          + R`<h4>Krok 1. Wydzielamy całości</h4>\[${wyr([[a, "x"], [b, ""]])}=${a}(${minus(c)})+${k}\quad\Rightarrow\quad f(x)=${a}+\frac{${k}}{${minus(c)}}\]<h4>Krok 2. Asymptoty</h4><p>\(x=${c}\) oraz \(y=${a}\).</p><h4>Krok 3. Dzielniki liczby ${k}</h4><p>\(${k}\) jest pierwsza, więc \(${minus(c)}\in\{-${k},-1,1,${k}\}\), czyli \(x\in\{${xs.join(",")}\}\).</p>`
          + wyn(R`asymptoty \(x=${c},\ y=${a}\); \(x\in\{${xs.join(",")}\}\).`),
        spr: () => { const z = []; for (let x = -40; x <= 40; x++) if (x !== c && Number.isInteger((a * x + b) / (x - c))) z.push(x); return z.join() === xs.join(); },
      };
    } },
    { dzial: CIAGI, typ: "Ciąg arytmetyczny: suma", pkt: 3, gen() {
      const a1 = los(-9, 9), r = niezero(-5, 6), m = los(2, 5), n = m + los(2, 6), k = los(12, 30);
      const am = a1 + (m - 1) * r, an = a1 + (n - 1) * r, S = ((2 * a1 + (k - 1) * r) * k) / 2;
      return {
        tresc: R`<p>W ciągu arytmetycznym \(a_{${m}}=${am}\) i \(a_{${n}}=${an}\). Oblicz sumę \(${k}\) początkowych wyrazów.</p>`,
        rozw: reg(R`<p>\(a_n=a_1+(n-1)r\), więc \(a_n-a_m=(n-m)r\). Suma: \(S_n=\dfrac{2a_1+(n-1)r}{2}\cdot n\).</p>`)
          + R`<h4>Krok 1. Różnica</h4>\[r=\frac{${an}-${nawias(am)}}{${n}-${m}}=${r}\]<h4>Krok 2. Pierwszy wyraz</h4>\[a_1=${am}-${m - 1}\cdot${nawias(r)}=${a1}\]<h4>Krok 3. Suma</h4>\[S_{${k}}=\frac{2\cdot${nawias(a1)}+${k - 1}\cdot${nawias(r)}}{2}\cdot${k}=${S}\]`
          + wyn(R`\(S_{${k}}=${S}\)`),
        spr: () => { let s = 0; for (let i = 0; i < k; i++) s += a1 + i * r; return s === S; },
      };
    } },
    { dzial: CIAGI, typ: "Ciąg geometryczny i arytmetyczny", pkt: 5, gen() {
      const a = los(1, 6), q = los(2, 5), k = a * (q - 1) ** 2, S = a * (1 + q + q * q), P = S - k, Q = 2 * S + k, d = nwd(P, Q);
      const t = (x, y, z) => `(${x},${y},${z})`;
      return {
        tresc: R`<p>Trzy liczby tworzą ciąg geometryczny, a ich suma to \(${S}\). Po zmniejszeniu trzeciej o \(${k}\) powstaje ciąg arytmetyczny. Wyznacz te liczby.</p>`,
        rozw: reg(R`<p>Ciąg geometryczny: \(a,aq,aq^2\). Trzy liczby tworzą ciąg arytmetyczny, gdy środkowa to średnia skrajnych: \(2y=x+z\).</p>`)
          + R`<h4>Krok 1. Warunek arytmetyczny</h4>\[2aq=a+aq^2-${k}\iff a(q-1)^2=${k}\]<h4>Krok 2. Suma</h4>\[a(1+q+q^2)=${S}\]<h4>Krok 3. Dzielimy równania (znika \(a\))</h4>\[${S}(q-1)^2=${k}(q^2+q+1)\iff ${wyr([[P / d, "q^2"], [-Q / d, "q"], [P / d, ""]])}=0\]<h4>Krok 4. Pierwiastki</h4><p>\(q=${q}\) lub \(q=\frac1{${q}}\) (iloczyn pierwiastków to 1).</p><h4>Krok 5. Liczby</h4><p>Dla \(q=${q}\): \(a=${a}\), liczby \(${t(a, a * q, a * q * q)}\). Dla \(q=\frac1{${q}}\): \(a=${a * q * q}\), liczby \(${t(a * q * q, a * q, a)}\).</p>`
          + wyn(R`\(${t(a, a * q, a * q * q)}\) lub \(${t(a * q * q, a * q, a)}\).`),
        spr: () => [[a, a * q, a * q * q], [a * q * q, a * q, a]].every(([x, y, z]) => x + y + z === S && y * y === x * z && 2 * y === x + z - k),
      };
    } },
    { dzial: TRYG, typ: "Równanie trygonometryczne kwadratowe", pkt: 4, gen() {
      // wartość podwojona -> rozwiązania w <0, 2π> jako wielokrotności π/6
      const tab = { cos: { "-2": [6], "-1": [4, 8], 0: [3, 9], 1: [2, 10], 2: [0, 12] }, sin: { "-2": [9], "-1": [7, 11], 0: [0, 6, 12], 1: [1, 5], 2: [3] } };
      const fn = wybierz(["sin", "cos"]), v = los(-2, 2);
      let w;
      do w = los(-2, 2); while (w === v);
      const kat = (n) => {
        if (!n) return "0";
        const d = nwd(n, 6), l = n / d, m = 6 / d, g = `${l === 1 ? "" : l}\\pi`;
        return m === 1 ? g : `\\frac{${g}}{${m}}`;
      };
      const ns = [...new Set([...tab[fn][v], ...tab[fn][w]])].sort((x, y) => x - y);
      const B = -2 * (v + w), C = v * w, row = wyr([[4, `\\${fn}^2x`], [B, `\\${fn} x`], [C, ""]]);
      return {
        tresc: R`<p>Rozwiąż równanie \(${row}=0\) w przedziale \(\langle0,2\pi\rangle\).</p>`,
        rozw: reg(R`<p>Podstawiamy \(t=\${fn} x\), gdzie \(t\in\langle-1,1\rangle\), i rozwiązujemy równanie kwadratowe: \(\Delta=b^2-4ac,\ t=\dfrac{-b\pm\sqrt\Delta}{2a}\).</p>`)
          + R`<h4>Krok 1. Podstawienie</h4>\[${wyr([[4, "t^2"], [B, "t"], [C, ""]])}=0\]<h4>Krok 2. Pierwiastki</h4>\[\Delta=${B * B - 16 * C},\qquad t_1=${ulamek(v, 2)},\quad t_2=${ulamek(w, 2)}\]<h4>Krok 3. Wracamy do \(x\)</h4><p>\(\${fn} x=${ulamek(v, 2)}\): \(x\in\{${tab[fn][v].map(kat).join(",\\ ")}\}\).</p><p>\(\${fn} x=${ulamek(w, 2)}\): \(x\in\{${tab[fn][w].map(kat).join(",\\ ")}\}\).</p>`
          + wyn(R`\(x\in\{${ns.map(kat).join(",\\ ")}\}\)`),
        spr: () => { const f = (x) => 4 * Math[fn](x) ** 2 + B * Math[fn](x) + C; let zle = 0; for (let n = 0; n <= 12; n++) if (ns.includes(n) !== Math.abs(f((n * Math.PI) / 6)) < 1e-9) zle++; return !zle; },
      };
    } },
    { dzial: TRYG, typ: "Kąt rozwarty: funkcje kąta podwojonego", pkt: 3, gen() {
      const [x, y, h] = wybierz([[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 15, 17], [15, 8, 17], [7, 24, 25], [24, 7, 25], [20, 21, 29], [9, 40, 41]]);
      return {
        tresc: R`<p>\(\sin\alpha=\frac{${x}}{${h}}\) i \(\alpha\in\left(\frac\pi2,\pi\right)\). Oblicz \(\operatorname{tg}\alpha\), \(\sin2\alpha\) i \(\cos2\alpha\).</p>`,
        rozw: reg(R`<p>Jedynka trygonometryczna \(\sin^2\alpha+\cos^2\alpha=1\). W II ćwiartce cosinus jest ujemny. \(\sin2\alpha=2\sin\alpha\cos\alpha\), \(\cos2\alpha=1-2\sin^2\alpha\).</p>`)
          + R`<h4>Krok 1. Cosinus</h4>\[\cos^2\alpha=1-\frac{${x * x}}{${h * h}}=\frac{${y * y}}{${h * h}}\quad\Rightarrow\quad\cos\alpha=-\frac{${y}}{${h}}\]<h4>Krok 2. Tangens</h4>\[\operatorname{tg}\alpha=\frac{\sin\alpha}{\cos\alpha}=${ulamek(-x, y)}\]<h4>Krok 3. Kąt podwojony</h4>\[\sin2\alpha=2\cdot\frac{${x}}{${h}}\cdot\left(-\frac{${y}}{${h}}\right)=${ulamek(-2 * x * y, h * h)},\qquad\cos2\alpha=1-2\cdot\frac{${x * x}}{${h * h}}=${ulamek(h * h - 2 * x * x, h * h)}\]`
          + wyn(R`\(\operatorname{tg}\alpha=${ulamek(-x, y)},\ \sin2\alpha=${ulamek(-2 * x * y, h * h)},\ \cos2\alpha=${ulamek(h * h - 2 * x * x, h * h)}\)`),
        spr: () => { const a = Math.PI - Math.asin(x / h); return bliskie(Math.tan(a), -x / y) && bliskie(Math.sin(2 * a), (-2 * x * y) / (h * h)) && bliskie(Math.cos(2 * a), (h * h - 2 * x * x) / (h * h)); },
      };
    } },
    { dzial: PLAN, typ: "Twierdzenie cosinusów, pole i okrąg opisany", pkt: 4, gen() {
      const [x, y, z, kat] = wybierz([[3, 8, 7, 60], [5, 8, 7, 60], [7, 15, 13, 60], [8, 15, 13, 60], [3, 5, 7, 120], [7, 8, 13, 120], [5, 16, 19, 120]]);
      const k = los(1, 4), a = x * k, b = y * k, c = z * k, zn = kat === 60 ? "-" : "+";
      const zSqrt3 = (l, m) => { const d = nwd(l, m), n = l / d, dd = m / d, g = `${n === 1 ? "" : n}\\sqrt3`; return dd === 1 ? g : `\\frac{${g}}{${dd}}`; };
      return {
        tresc: R`<p>W trójkącie dwa boki mają długości \(${a}\) i \(${b}\), a kąt między nimi ma \(${kat}^\circ\). Oblicz trzeci bok, pole i promień okręgu opisanego.</p>`,
        rozw: reg(R`<p>Twierdzenie cosinusów: \(c^2=a^2+b^2-2ab\cos\gamma\). Pole: \(P=\frac12ab\sin\gamma\). Twierdzenie sinusów: \(\dfrac{c}{\sin\gamma}=2R\). \(\cos${kat}^\circ=${kat === 60 ? "" : "-"}\frac12\), \(\sin${kat}^\circ=\frac{\sqrt3}2\).</p>`)
          + R`<h4>Krok 1. Trzeci bok</h4>\[c^2=${a * a}+${b * b}${zn}${a * b}=${c * c}\quad\Rightarrow\quad c=${c}\]<h4>Krok 2. Pole</h4>\[P=\frac12\cdot${a}\cdot${b}\cdot\frac{\sqrt3}2=${zSqrt3(a * b, 4)}\]<h4>Krok 3. Promień</h4>\[R=\frac{c}{2\sin\gamma}=\frac{${c}}{\sqrt3}=${zSqrt3(c, 3)}\]`
          + wyn(R`\(c=${c},\ P=${zSqrt3(a * b, 4)},\ R=${zSqrt3(c, 3)}\)`),
        spr: () => bliskie(Math.sqrt(a * a + b * b - 2 * a * b * Math.cos((kat * Math.PI) / 180)), c),
      };
    } },
    { dzial: PLAN, typ: "Trójkąt prostokątny: promienie i wysokość", pkt: 3, gen() {
      const [x, y, z] = wybierz([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [20, 21, 29], [9, 40, 41]]);
      const k = los(1, 5), a = x * k, b = y * k, c = z * k, r = (a + b - c) / 2;
      return {
        tresc: R`<p>Przyprostokątne trójkąta prostokątnego mają \(${a}\) i \(${b}\). Oblicz promień okręgu wpisanego, opisanego i wysokość opuszczoną na przeciwprostokątną.</p>`,
        rozw: reg(R`<p>Pitagoras: \(c^2=a^2+b^2\). W trójkącie prostokątnym \(r=\dfrac{a+b-c}{2}\), \(R=\dfrac c2\). Pole na dwa sposoby: \(\frac12ab=\frac12ch\).</p>`)
          + R`<h4>Krok 1</h4>\[c=\sqrt{${a * a}+${b * b}}=${c}\]<h4>Krok 2</h4>\[r=\frac{${a}+${b}-${c}}{2}=${r},\qquad R=${ulamek(c, 2)}\]<h4>Krok 3</h4>\[h=\frac{ab}{c}=${ulamek(a * b, c)}\]`
          + wyn(R`\(r=${r},\ R=${ulamek(c, 2)},\ h=${ulamek(a * b, c)}\)`),
        spr: () => c * c === a * a + b * b && bliskie(r, (a * b) / (a + b + c)),
      };
    } },
    { dzial: ANAL, typ: "Styczne do okręgu równoległe do prostej", pkt: 4, gen() {
      const [A, B, N] = wybierz([[3, 4, 5], [4, 3, 5], [4, -3, 5], [5, 12, 13], [12, -5, 13]]);
      const p = los(-6, 6), q = los(-6, 6), r = los(1, 7), w = A * p + B * q, c1 = N * r - w, c2 = -N * r - w;
      const prosta = (c) => `${wyr([[A, "x"], [B, "y"], [c, ""]])}=0`;
      const okr = `${wyr([[1, "x^2"], [1, "y^2"], [-2 * p, "x"], [-2 * q, "y"], [p * p + q * q - r * r, ""]])}=0`;
      return {
        tresc: R`<p>Wyznacz równania stycznych do okręgu \(${okr}\) równoległych do prostej \(${prosta(0)}\).</p>`,
        rozw: reg(R`<p>Okrąg \((x-a)^2+(y-b)^2=r^2\). Proste równoległe do \(Ax+By=0\) to \(Ax+By+C=0\). Styczna: odległość od środka równa \(r\), gdzie \(d=\dfrac{|Aa+Bb+C|}{\sqrt{A^2+B^2}}\).</p>`)
          + R`<h4>Krok 1. Środek i promień (zwijamy do kwadratów)</h4>\[(${wyr([[1, "x"], [-p, ""]])})^2+(${wyr([[1, "y"], [-q, ""]])})^2=${r * r},\quad S=(${p},${q}),\ r=${r}\]<h4>Krok 2. Warunek styczności</h4>\[\frac{|${w ? `${w}+` : ""}C|}{${N}}=${r}\]<h4>Krok 3. Moduł</h4><p>\(${w}+C=\pm ${N * r}\), więc \(C=${c1}\) lub \(C=${c2}\).</p>`
          + wyn(R`\(${prosta(c1)}\) oraz \(${prosta(c2)}\).`),
        spr: () => [c1, c2].every((c) => bliskie(Math.abs(w + c) / Math.hypot(A, B), r)),
      };
    } },
    { dzial: ANAL, typ: "Punkt symetryczny względem prostej", pkt: 4, gen() {
      const [A, B] = wybierz([[1, 1], [1, -1], [2, 1], [1, -2], [3, 1], [2, -3], [1, 2]]);
      const x = los(-6, 6), y = los(-6, 6), t = niezero(-2, 2), N = A * A + B * B, C = t * N - A * x - B * y;
      const M = [x - t * A, y - t * B], Q = [x - 2 * t * A, y - 2 * t * B];
      const prosta = `${wyr([[A, "x"], [B, "y"], [C, ""]])}=0`;
      return {
        tresc: R`<p>Znajdź punkt \(P'\) symetryczny do \(P=(${x},${y})\) względem prostej \(${prosta}\).</p>`,
        rozw: reg(R`<p>Prosta \(PP'\) jest prostopadła do osi symetrii, więc biegnie w kierunku wektora \([A,B]\). Punkt \(M\) przecięcia jest środkiem odcinka \(PP'\).</p>`)
          + R`<h4>Krok 1. Punkt na prostej prostopadłej</h4>\[M=(${x}${wyr([[A, "s"]]).replace(/^(?!-)/, "+")},\ ${y}${wyr([[B, "s"]]).replace(/^(?!-)/, "+")})\]<h4>Krok 2. M leży na osi</h4>\[${A}\cdot(${x}+${nawias(A)}s)+${nawias(B)}\cdot(${y}+${nawias(B)}s)+${nawias(C)}=0\iff s=${-t}\]<p>Stąd \(M=(${M})\).</p><h4>Krok 3. Środek odcinka</h4>\[P'=(2x_M-x_P,\ 2y_M-y_P)=(${Q})\]`
          + wyn(R`\(P'=(${Q})\)`),
        spr: () => A * M[0] + B * M[1] + C === 0 && (Q[0] - x) * B === (Q[1] - y) * A && (Q[0] + x) / 2 === M[0] && (Q[1] + y) / 2 === M[1],
      };
    } },
    { dzial: STER, typ: "Ostrosłup prawidłowy czworokątny", pkt: 4, gen() {
      const [x, y, z] = wybierz([[3, 4, 5], [4, 3, 5], [5, 12, 13], [12, 5, 13], [8, 15, 17], [15, 8, 17]]);
      const k = los(1, 3), pol = x * k, H = y * k, s = z * k, a = 2 * pol, V = ulamek(a * a * H, 3), Pc = a * a + 2 * a * s;
      return {
        tresc: R`<p>Ostrosłup prawidłowy czworokątny ma krawędź podstawy \(${a}\) i wysokość \(${H}\). Oblicz objętość, pole całkowite i tangens kąta między ścianą boczną a podstawą.</p>`,
        rozw: reg(R`<p>\(V=\frac13P_pH\). Wysokość ściany \(h_b\) liczymy z trójkąta prostokątnego: \(H\), połowa krawędzi podstawy, \(h_b\). Kąt ściany z podstawą leży między \(h_b\) a odcinkiem \(\frac a2\).</p>`)
          + R`<h4>Krok 1. Objętość</h4>\[V=\frac13\cdot${a}^2\cdot${H}=${V}\]<h4>Krok 2. Wysokość ściany</h4>\[h_b=\sqrt{${pol}^2+${H}^2}=${s}\]<h4>Krok 3. Pole całkowite</h4>\[P_c=a^2+4\cdot\frac12ah_b=${a * a}+${2 * a * s}=${Pc}\]<h4>Krok 4. Tangens</h4>\[\operatorname{tg}\beta=\frac{H}{a/2}=${ulamek(H, pol)}\]`
          + wyn(R`\(V=${V},\ P_c=${Pc},\ \operatorname{tg}\beta=${ulamek(H, pol)}\)`),
        spr: () => s * s === pol * pol + H * H && Pc === a * a + 4 * ((a * s) / 2),
      };
    } },
    { dzial: STER, typ: "Przekątna prostopadłościanu", pkt: 3, gen() {
      const [x, y, z, d0] = wybierz([[1, 2, 2, 3], [2, 3, 6, 7], [1, 4, 8, 9], [3, 4, 12, 13], [2, 6, 9, 11], [6, 6, 7, 11], [4, 4, 7, 9]]);
      const k = los(1, 4), a = x * k, b = y * k, c = z * k, d = d0 * k, P = 2 * (a * b + b * c + a * c);
      return {
        tresc: R`<p>Krawędzie prostopadłościanu: \(a=${a}\), \(b=${b}\) (podstawa) i \(c=${c}\) (wysokość). Oblicz przekątną, sinus kąta jej nachylenia do podstawy i pole całkowite.</p>`,
        rozw: reg(R`<p>Przekątna: \(d=\sqrt{a^2+b^2+c^2}\) (dwa razy Pitagoras). Rzut przekątnej na podstawę to przekątna podstawy, więc \(\sin\alpha=\dfrac cd\).</p>`)
          + R`<h4>Krok 1</h4>\[d=\sqrt{${a * a}+${b * b}+${c * c}}=${d}\]<h4>Krok 2</h4>\[\sin\alpha=\frac{${c}}{${d}}=${ulamek(c, d)}\]<h4>Krok 3</h4>\[P_c=2(ab+bc+ac)=${P}\]`
          + wyn(R`\(d=${d},\ \sin\alpha=${ulamek(c, d)},\ P_c=${P}\)`),
        spr: () => d * d === a * a + b * b + c * c,
      };
    } },
    { dzial: KOMB, typ: "Liczby parzyste o różnych cyfrach", pkt: 3, gen() {
      const m = los(5, 9), n = los(3, 4), e = Math.floor(m / 2);
      const zero = nPk(m, n - 1), inne = e * (m - 1) * nPk(m - 1, n - 2), wynik = zero + inne;
      return {
        tresc: R`<p>Ile jest liczb parzystych \(${n}\)-cyfrowych o różnych cyfrach ze zbioru \(\{0,1,\ldots,${m}\}\)?</p>`,
        rozw: reg(R`<p>Reguła mnożenia: mnożymy liczby możliwości kolejnych wyborów. Reguła dodawania: rozłączne przypadki dodajemy. Pierwsza cyfra nie może być zerem, ostatnia musi być parzysta.</p>`)
          + R`<h4>Krok 1. Ostatnia cyfra to 0</h4><p>Pozostałe \(${n - 1}\) miejsc wypełniamy różnymi cyframi spośród \(${m}\): \(${zero}\).</p><h4>Krok 2. Ostatnia cyfra parzysta, niezerowa</h4><p>Możliwości: \(${e}\). Pierwsza cyfra (nie 0, nie ostatnia): \(${m - 1}\). Środkowe miejsca: \(${nPk(m - 1, n - 2)}\). Razem \(${e}\cdot${m - 1}\cdot${nPk(m - 1, n - 2)}=${inne}\).</p><h4>Krok 3. Suma</h4>\[${zero}+${inne}=${wynik}\]`
          + wyn(R`\(${wynik}\)`),
        spr: () => { let ile = 0; for (let x = 10 ** (n - 1); x < 10 ** n; x += 2) { const s = String(x); if (new Set(s).size === n && [...s].every((ch) => +ch <= m)) ile++; } return ile === wynik; },
      };
    } },
    { dzial: KOMB, typ: "Prawdopodobieństwo całkowite", pkt: 4, gen() {
      const a = los(2, 6), b = los(2, 6), c = los(1, 5), d = los(1, 5);
      const L = a * (c + 1) + b * c, M = (a + b) * (c + d + 1);
      return {
        tresc: R`<p>W urnie I jest \(${a}\) kul białych i \(${b}\) czarnych, w urnie II \(${c}\) białych i \(${d}\) czarnych. Losujemy kulę z urny I, wkładamy ją do urny II i losujemy kulę z urny II. Oblicz prawdopodobieństwo, że będzie biała.</p>`,
        rozw: reg(R`<p>Prawdopodobieństwo całkowite: \(P(A)=P(A|B_1)P(B_1)+P(A|B_2)P(B_2)\), gdzie zdarzenia \(B_1,B_2\) wykluczają się i wyczerpują wszystkie możliwości.</p>`)
          + R`<h4>Krok 1. Pierwsze losowanie</h4>\[P(B_1)=\frac{${a}}{${a + b}}\ (\text{biała}),\qquad P(B_2)=\frac{${b}}{${a + b}}\ (\text{czarna})\]<h4>Krok 2. Drugie losowanie (w urnie II jest ${c + d + 1} kul)</h4>\[P(A|B_1)=\frac{${c + 1}}{${c + d + 1}},\qquad P(A|B_2)=\frac{${c}}{${c + d + 1}}\]<h4>Krok 3</h4>\[P(A)=\frac{${a}}{${a + b}}\cdot\frac{${c + 1}}{${c + d + 1}}+\frac{${b}}{${a + b}}\cdot\frac{${c}}{${c + d + 1}}=${ulamek(L, M)}\]`
          + wyn(R`\(P(A)=${ulamek(L, M)}\)`),
        spr: () => bliskie(L / M, (a / (a + b)) * ((c + 1) / (c + d + 1)) + (b / (a + b)) * (c / (c + d + 1))),
      };
    } },
    { dzial: GRAN, typ: "Granica funkcji (symbol 0/0)", pkt: 2, gen() {
      const p = niezero(-7, 7);
      let q;
      do q = los(-8, 8); while (q === p || q === -p);
      return {
        tresc: R`<p>Oblicz \(\displaystyle\lim_{x\to ${p}}\frac{${wyr([[1, "x^2"], [-(p + q), "x"], [p * q, ""]])}}{x^2-${p * p}}\).</p>`,
        rozw: reg(R`<p>Gdy licznik i mianownik zerują się w \(x=x_0\), oba dzielą się przez \(x-x_0\). Skracamy ten czynnik i dopiero wtedy podstawiamy.</p>`)
          + R`<h4>Krok 1. Rozkład</h4>\[\frac{(${minus(p)})(${minus(q)})}{(${minus(p)})(${minus(-p)})}\]<h4>Krok 2. Skracamy i podstawiamy</h4>\[\lim_{x\to ${p}}\frac{${minus(q)}}{${minus(-p)}}=\frac{${p - q}}{${2 * p}}=${ulamek(p - q, 2 * p)}\]`
          + wyn(R`\(${ulamek(p - q, 2 * p)}\)`),
        spr: () => { const x = p + 1e-7; return Math.abs((x * x - (p + q) * x + p * q) / (x * x - p * p) - (p - q) / (2 * p)) < 1e-4; },
      };
    } },
    { dzial: GRAN, typ: "Styczna do wykresu", pkt: 3, gen() {
      const a = niezero(-3, 3), b = los(-6, 6), c = los(-9, 9), x0 = niezero(-3, 3);
      const f = (x) => x ** 3 + a * x * x + b * x + c, m = 3 * x0 * x0 + 2 * a * x0 + b, y0 = f(x0), n = y0 - m * x0;
      return {
        tresc: R`<p>Wyznacz równanie stycznej do wykresu \(f(x)=${wyr([[1, "x^3"], [a, "x^2"], [b, "x"], [c, ""]])}\) w punkcie o odciętej \(x_0=${x0}\).</p>`,
        rozw: reg(R`<p>Styczna: \(y=f'(x_0)(x-x_0)+f(x_0)\). Pochodna potęgi: \((x^n)'=nx^{n-1}\).</p>`)
          + R`<h4>Krok 1. Wartość</h4>\[f(${x0})=${y0}\]<h4>Krok 2. Pochodna</h4>\[f'(x)=${wyr([[3, "x^2"], [2 * a, "x"], [b, ""]])},\qquad f'(${x0})=${m}\]<h4>Krok 3. Równanie</h4>\[y=${m}(x-${nawias(x0)})+${nawias(y0)}=${wyr([[m, "x"], [n, ""]])}\]`
          + wyn(R`\(y=${wyr([[m, "x"], [n, ""]])}\)`),
        spr: () => Math.abs((f(x0 + 1e-5) - f(x0 - 1e-5)) / 2e-5 - m) < 1e-3 && m * x0 + n === y0,
      };
    } },
    { dzial: GRAN, typ: "Optymalizacja: najmniejsze pole trójkąta", pkt: 5, gen() {
      const p = los(1, 9), q = los(1, 9), pole = 2 * p * q;
      return {
        tresc: R`<p>Przez punkt \((${p},${q})\) prowadzimy prostą przecinającą dodatnie półosie układu. Wyznacz prostą, dla której trójkąt odcięty z I ćwiartki ma najmniejsze pole.</p>`,
        rozw: reg(R`<p>Prosta przez \((x_0,y_0)\): \(y-y_0=a(x-x_0)\). Aby przecinała obie dodatnie półosie, musi być \(a\lt0\). Minimum: pochodna zeruje się i zmienia znak z minusa na plus.</p>`)
          + R`<h4>Krok 1. Punkty na osiach</h4><p>Oś \(Oy\): \(${q}-${p}a\). Oś \(Ox\): \(${p}-\frac{${q}}{a}\).</p><h4>Krok 2. Pole jako funkcja</h4>\[P(a)=\frac12\left(${p}-\frac{${q}}{a}\right)(${q}-${p}a)=\frac12\left(${2 * p * q}-${p * p}a-\frac{${q * q}}{a}\right),\quad a\lt0\]<h4>Krok 3. Pochodna</h4>\[P'(a)=\frac12\left(-${p * p}+\frac{${q * q}}{a^2}\right)=0\iff a=-${ulamek(q, p)}\]<p>Dla \(a\lt-${ulamek(q, p)}\) pochodna jest ujemna, dla większych dodatnia, więc to minimum.</p><h4>Krok 4. Wynik</h4>\[P_{min}=${pole}\]`
          + wyn(R`\(y-${q}=-${ulamek(q, p)}(x-${p})\), pole \(${pole}\).`),
        spr: () => { const P = (a) => 0.5 * (p - q / a) * (q - p * a), a = -q / p; return bliskie(P(a), pole) && P(a * 1.01) > pole && P(a * 0.99) > pole; },
      };
    } },
  ];
})();

const losujZadanie = (dzial) => {
  const pula = SZABLONY.filter((s) => !dzial || s.dzial === dzial);
  const s = pula[Math.floor(Math.random() * pula.length)];
  return { dzial: s.dzial, typ: s.typ, pkt: s.pkt, ...s.gen() };
};

if (typeof module !== "undefined") module.exports = { SZABLONY, losujZadanie };
