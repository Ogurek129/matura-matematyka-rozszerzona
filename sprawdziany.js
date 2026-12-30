// Pięć własnych sprawdzianów. Wyniki sprawdza tools/audyt/sprawdziany.py.
const SPRAWDZIANY = (() => {
  const R = String.raw;
  const z = (pkt, dzial, typ, tresc, rozw) => ({ pkt, dzial, typ, tresc, rozw });
  const reg = (t) => `<div class="rule">${t}</div>`;
  const wyn = (t) => `<div class="wynik"><p><b>Odpowiedź:</b> ${t}</p></div>`;
  const LICZBY = "Liczby, wyrażenia, logarytmy", ROWN = "Równania i nierówności", CIAGI = "Ciągi", TRYG = "Trygonometria",
    PLAN = "Planimetria", ANAL = "Geometria analityczna", STER = "Stereometria", KOMB = "Kombinatoryka i prawdopodobieństwo",
    GRAN = "Analiza: granice i pochodne";

  const lista = [
    ["Sprawdzian 1: liczby, równania, funkcje", [
      z(2, LICZBY, "Zamiana podstawy logarytmu",
        R`<p>Niech \(a=\log_2 3\). Wyraź \(\log_6 24\) za pomocą \(a\).</p>`,
        reg(R`<p>\(\log_p q=\dfrac{\log_2q}{\log_2p}\), \(\log_2(xy)=\log_2x+\log_2y\), \(\log_22^k=k\).</p>`)
        + R`<h4>Krok 1. Zmiana podstawy</h4>\[\log_6 24=\frac{\log_2 24}{\log_2 6}\]<h4>Krok 2. Rozkład</h4><p>\(24=2^3\cdot3\), \(6=2\cdot3\).</p>\[\frac{3+\log_23}{1+\log_23}=\frac{3+a}{1+a}\]`
        + wyn(R`\(\dfrac{3+a}{1+a}\)`)),
      z(3, LICZBY, "Dowód podzielności",
        R`<p>Wykaż, że dla każdej nieparzystej liczby całkowitej \(n\) liczba \(n^4-1\) jest podzielna przez \(16\).</p>`,
        reg(R`<p>\(x^2-y^2=(x-y)(x+y)\). Liczbę nieparzystą zapisujemy jako \(n=2k+1\). Z dwóch kolejnych liczb całkowitych jedna jest parzysta.</p>`)
        + R`<h4>Krok 1. Rozkład</h4>\[n^4-1=(n^2-1)(n^2+1)\]<h4>Krok 2. Pierwszy czynnik</h4>\[n^2-1=(2k+1)^2-1=4k(k+1)\]<p>\(k(k+1)\) jest parzyste, więc \(n^2-1\) dzieli się przez \(8\).</p><h4>Krok 3. Drugi czynnik</h4>\[n^2+1=4k^2+4k+2=2(2k^2+2k+1)\]<p>Dzieli się przez \(2\). Iloczyn dzieli się więc przez \(8\cdot2=16\).</p>`
        + wyn("co należało wykazać.")),
      z(3, ROWN, "Nierówność z dwiema wartościami bezwzględnymi",
        R`<p>Rozwiąż nierówność \(|x-1|+|x+3|\le 6\).</p>`,
        reg(R`<p>\(|w|=w\) dla \(w\ge0\), \(|w|=-w\) dla \(w\lt0\). Liczymy osobno w przedziałach wyznaczonych przez \(-3\) i \(1\).</p>`)
        + R`<h4>Krok 1. \(x\lt-3\)</h4><p>\(-x+1-x-3\le6\iff-2x-2\le6\iff x\ge-4\). Zostaje \(\langle-4,-3)\).</p><h4>Krok 2. \(-3\le x\lt1\)</h4><p>\(1-x+x+3=4\le6\): prawda w całym przedziale.</p><h4>Krok 3. \(x\ge1\)</h4><p>\(2x+2\le6\iff x\le2\). Zostaje \(\langle1,2\rangle\).</p>`
        + wyn(R`\(x\in\langle-4,2\rangle\)`)),
      z(4, ROWN, "Równanie kwadratowe z parametrem",
        R`<p>Dla jakich \(m\) równanie \(x^2-2mx+m+6=0\) ma dwa różne pierwiastki spełniające \(x_1^2+x_2^2=30\)?</p>`,
        reg(R`<p>Dwa różne pierwiastki: \(\Delta\gt0\). Viète: \(x_1+x_2=-\frac ba\), \(x_1x_2=\frac ca\). \(x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2\).</p>`)
        + R`<h4>Krok 1. \(\Delta\)</h4>\[\Delta=4m^2-4m-24\gt0\iff(m-3)(m+2)\gt0\iff m\lt-2\ \lor\ m\gt3\]<h4>Krok 2. Viète</h4>\[x_1^2+x_2^2=4m^2-2(m+6)=4m^2-2m-12\]<h4>Krok 3. Równanie</h4>\[4m^2-2m-12=30\iff2m^2-m-21=0\]<p>\(\Delta_m=1+168=169\), \(m=\frac{1\pm13}{4}\), czyli \(m=-3\) lub \(m=\frac72\).</p><h4>Krok 4. Warunek</h4><p>\(-3\lt-2\) i \(\frac72\gt3\): obie pasują.</p>`
        + wyn(R`\(m\in\left\{-3,\ \tfrac72\right\}\)`)),
      z(4, ROWN, "Wielomiany",
        R`<p>Wielomian \(W(x)=x^3+ax^2+bx-6\) jest podzielny przez \(x-1\), a reszta z dzielenia przez \(x+1\) wynosi \(-8\). Wyznacz \(a,b\) i rozwiąż \(W(x)\gt0\).</p>`,
        reg(R`<p>Reszta z dzielenia przez \(x-p\) to \(W(p)\). Podzielność przez \(x-p\) oznacza \(W(p)=0\).</p>`)
        + R`<h4>Krok 1. Układ</h4>\[W(1)=a+b-5=0,\qquad W(-1)=a-b-7=-8\]<p>Czyli \(a+b=5\), \(a-b=-1\), stąd \(a=2,\ b=3\).</p><h4>Krok 2. Rozkład</h4>\[x^3+2x^2+3x-6=(x-1)(x^2+3x+6)\]<h4>Krok 3. Znak</h4><p>Dla \(x^2+3x+6\) mamy \(\Delta=9-24\lt0\), więc jest zawsze dodatni. Znak \(W\) to znak \(x-1\).</p>`
        + wyn(R`\(a=2,\ b=3,\ x\in(1,\infty)\)`)),
      z(4, ROWN, "Nierówność wymierna",
        R`<p>Rozwiąż \(\dfrac{2x+1}{x-1}\ge x+1\).</p>`,
        reg(R`<p>Nie mnożymy przez \(x-1\), bo nie znamy jego znaku. Przenosimy wszystko na jedną stronę. \(\dfrac{L}{M}\le0\iff L\cdot M\le0\) i \(M\ne0\).</p>`)
        + R`<h4>Krok 1. Dziedzina</h4><p>\(x\ne1\).</p><h4>Krok 2. Wspólny mianownik</h4>\[\frac{2x+1-(x+1)(x-1)}{x-1}\ge0\iff\frac{x^2-2x-2}{x-1}\le0\]<h4>Krok 3. Miejsca zerowe</h4><p>\(x^2-2x-2=0\): \(x=1\pm\sqrt3\).</p><h4>Krok 4. Wężyk</h4>\[(x-1+\sqrt3)(x-1)(x-1-\sqrt3)\le0\]`
        + wyn(R`\(x\in(-\infty,1-\sqrt3\rangle\cup(1,1+\sqrt3\rangle\)`)),
    ]],
    ["Sprawdzian 2: ciągi i trygonometria", [
      z(2, CIAGI, "Ciąg arytmetyczny: suma",
        R`<p>W ciągu arytmetycznym \(a_3=7\), \(a_8=22\). Oblicz \(S_{20}\).</p>`,
        reg(R`<p>\(a_n-a_m=(n-m)r\), \(S_n=\dfrac{2a_1+(n-1)r}{2}\cdot n\).</p>`)
        + R`<h4>Krok 1</h4>\[5r=22-7\Rightarrow r=3,\qquad a_1=7-2\cdot3=1\]<h4>Krok 2</h4>\[S_{20}=\frac{2+19\cdot3}{2}\cdot20=590\]`
        + wyn(R`\(590\)`)),
      z(4, CIAGI, "Szereg geometryczny",
        R`<p>Rozwiąż równanie \(1+\dfrac1x+\dfrac1{x^2}+\ldots=2x-3\).</p>`,
        reg(R`<p>Szereg geometryczny jest zbieżny, gdy \(|q|\lt1\), i wtedy \(S=\dfrac{a_1}{1-q}\).</p>`)
        + R`<h4>Krok 1. Zbieżność</h4><p>\(q=\frac1x\), \(\left|\frac1x\right|\lt1\iff|x|\gt1\).</p><h4>Krok 2. Suma</h4>\[S=\frac{1}{1-\frac1x}=\frac{x}{x-1}\]<h4>Krok 3. Równanie</h4>\[x=(2x-3)(x-1)\iff2x^2-6x+3=0\iff x=\frac{3\pm\sqrt3}{2}\]<h4>Krok 4. Warunek</h4><p>\(\frac{3+\sqrt3}2\approx2{,}37\) pasuje, \(\frac{3-\sqrt3}2\approx0{,}63\) odpada.</p>`
        + wyn(R`\(x=\dfrac{3+\sqrt3}{2}\)`)),
      z(5, CIAGI, "Ciąg geometryczny i arytmetyczny",
        R`<p>Trzy liczby tworzą ciąg geometryczny o sumie \(26\). Po dodaniu do nich odpowiednio \(1, 6, 3\) powstaje ciąg arytmetyczny. Wyznacz te liczby.</p>`,
        reg(R`<p>Geometryczny: \(a,aq,aq^2\). Arytmetyczny: \(2y=x+z\).</p>`)
        + R`<h4>Krok 1. Warunek arytmetyczny</h4>\[2(aq+6)=a+1+aq^2+3\iff a(q-1)^2=8\]<h4>Krok 2. Suma</h4>\[a(1+q+q^2)=26\]<h4>Krok 3. Dzielimy stronami</h4>\[\frac{q^2+q+1}{(q-1)^2}=\frac{13}{4}\iff4q^2+4q+4=13q^2-26q+13\iff3q^2-10q+3=0\]<h4>Krok 4</h4><p>\(q=3\) daje \(a=2\). \(q=\frac13\) daje \(a=18\).</p>`
        + wyn(R`\((2,6,18)\) lub \((18,6,2)\)`)),
      z(2, TRYG, "Funkcje kąta podwojonego",
        R`<p>\(\sin\alpha=\frac35\), \(\alpha\in\left(\frac\pi2,\pi\right)\). Oblicz \(\operatorname{tg}\alpha\) i \(\cos2\alpha\).</p>`,
        reg(R`<p>\(\sin^2\alpha+\cos^2\alpha=1\), w II ćwiartce \(\cos\alpha\lt0\), \(\cos2\alpha=1-2\sin^2\alpha\).</p>`)
        + R`<h4>Krok 1</h4>\[\cos\alpha=-\sqrt{1-\frac9{25}}=-\frac45,\qquad\operatorname{tg}\alpha=-\frac34\]<h4>Krok 2</h4>\[\cos2\alpha=1-\frac{18}{25}=\frac7{25}\]`
        + wyn(R`\(\operatorname{tg}\alpha=-\frac34,\ \cos2\alpha=\frac7{25}\)`)),
      z(3, TRYG, "Równanie trygonometryczne",
        R`<p>Rozwiąż \(\sin2x=\cos x\) w przedziale \(\langle0,2\pi\rangle\).</p>`,
        reg(R`<p>\(\sin2x=2\sin x\cos x\). Nie dzielimy przez \(\cos x\) (zgubilibyśmy rozwiązania), tylko wyłączamy przed nawias.</p>`)
        + R`<h4>Krok 1</h4>\[2\sin x\cos x-\cos x=0\iff\cos x(2\sin x-1)=0\]<h4>Krok 2</h4><p>\(\cos x=0\): \(x=\frac\pi2,\frac{3\pi}2\). \(\sin x=\frac12\): \(x=\frac\pi6,\frac{5\pi}6\).</p>`
        + wyn(R`\(x\in\left\{\frac\pi6,\frac\pi2,\frac{5\pi}6,\frac{3\pi}2\right\}\)`)),
      z(2, TRYG, "Dowód tożsamości",
        R`<p>Wykaż, że jeśli \(\sin2x\ne0\), to \(\dfrac{1-\cos2x}{\sin2x}=\operatorname{tg}x\).</p>`,
        reg(R`<p>\(\cos2x=1-2\sin^2x\), \(\sin2x=2\sin x\cos x\), \(\operatorname{tg}x=\dfrac{\sin x}{\cos x}\).</p>`)
        + R`<h4>Przekształcamy lewą stronę</h4>\[\frac{1-(1-2\sin^2x)}{2\sin x\cos x}=\frac{2\sin^2x}{2\sin x\cos x}=\frac{\sin x}{\cos x}=\operatorname{tg}x\]<p>Skracać wolno, bo \(\sin2x\ne0\) oznacza \(\sin x\ne0\) i \(\cos x\ne0\).</p>`
        + wyn("co należało wykazać.")),
    ]],
    ["Sprawdzian 3: planimetria i geometria analityczna", [
      z(4, PLAN, "Twierdzenie cosinusów, okręgi",
        R`<p>Dwa boki trójkąta mają długości \(5\) i \(8\), a kąt między nimi \(60^\circ\). Oblicz pole oraz promienie okręgów wpisanego i opisanego.</p>`,
        reg(R`<p>\(c^2=a^2+b^2-2ab\cos\gamma\), \(P=\frac12ab\sin\gamma\), \(r=\dfrac Pp\) (\(p\) to połowa obwodu), \(\dfrac{c}{\sin\gamma}=2R\).</p>`)
        + R`<h4>Krok 1</h4>\[c^2=25+64-40=49\Rightarrow c=7\]<h4>Krok 2</h4>\[P=\frac12\cdot5\cdot8\cdot\frac{\sqrt3}2=10\sqrt3\]<h4>Krok 3</h4>\[p=\frac{5+8+7}2=10,\qquad r=\sqrt3\]<h4>Krok 4</h4>\[R=\frac{7}{2\cdot\frac{\sqrt3}2}=\frac{7\sqrt3}{3}\]`
        + wyn(R`\(P=10\sqrt3,\ r=\sqrt3,\ R=\frac{7\sqrt3}3\)`)),
      z(3, PLAN, "Dowód: pola w trapezie",
        R`<p>Przekątne trapezu \(ABCD\) (\(AB\parallel CD\)) przecinają się w punkcie \(S\). Wykaż, że trójkąty \(ADS\) i \(BCS\) mają równe pola.</p>`,
        reg(R`<p>Trójkąty o tej samej podstawie i tej samej wysokości mają równe pola.</p>`)
        + R`<h4>Krok 1</h4><p>Trójkąty \(ABD\) i \(ABC\) mają wspólną podstawę \(AB\). Punkty \(D\) i \(C\) leżą na prostej równoległej do \(AB\), więc wysokości są równe. Zatem \(P_{ABD}=P_{ABC}\).</p><h4>Krok 2</h4><p>Od obu pól odejmujemy wspólną część, trójkąt \(ABS\):</p>\[P_{ADS}=P_{ABD}-P_{ABS}=P_{ABC}-P_{ABS}=P_{BCS}\]`
        + wyn("co należało wykazać.")),
      z(3, PLAN, "Równoległobok",
        R`<p>Boki równoległoboku mają \(6\) i \(10\), a jedna przekątna \(14\). Oblicz kąt leżący naprzeciw tej przekątnej i długość drugiej przekątnej.</p>`,
        reg(R`<p>Twierdzenie cosinusów. Sąsiednie kąty równoległoboku sumują się do \(180^\circ\), a \(\cos(180^\circ-\beta)=-\cos\beta\).</p>`)
        + R`<h4>Krok 1</h4>\[196=36+100-120\cos\beta\Rightarrow\cos\beta=-\frac12\Rightarrow\beta=120^\circ\]<h4>Krok 2. Druga przekątna (kąt \(60^\circ\))</h4>\[f^2=36+100-120\cdot\frac12=76\Rightarrow f=2\sqrt{19}\]`
        + wyn(R`\(120^\circ,\ 2\sqrt{19}\)`)),
      z(4, ANAL, "Styczne do okręgu",
        R`<p>Wyznacz styczne do okręgu \(x^2+y^2-4x+2y-20=0\) równoległe do prostej \(3x+4y=0\).</p>`,
        reg(R`<p>Równoległe: \(3x+4y+C=0\). Styczna: odległość środka od prostej równa promieniowi, \(d=\dfrac{|Aa+Bb+C|}{\sqrt{A^2+B^2}}\).</p>`)
        + R`<h4>Krok 1</h4>\[(x-2)^2+(y+1)^2=25,\quad S=(2,-1),\ r=5\]<h4>Krok 2</h4>\[\frac{|6-4+C|}{5}=5\iff|C+2|=25\iff C=23\ \lor\ C=-27\]`
        + wyn(R`\(3x+4y+23=0\) oraz \(3x+4y-27=0\)`)),
      z(3, ANAL, "Kąt prosty",
        R`<p>Dane są \(A=(1,2)\), \(B=(7,4)\). Znajdź na osi \(Ox\) punkty \(C\), dla których kąt \(ACB\) jest prosty.</p>`,
        reg(R`<p>Wektory są prostopadłe, gdy ich iloczyn skalarny \(u_1v_1+u_2v_2=0\).</p>`)
        + R`<h4>Krok 1</h4><p>\(C=(x,0)\), \(\vec{CA}=[1-x,2]\), \(\vec{CB}=[7-x,4]\).</p><h4>Krok 2</h4>\[(1-x)(7-x)+8=0\iff x^2-8x+15=0\iff x=3\ \lor\ x=5\]`
        + wyn(R`\(C=(3,0)\) lub \(C=(5,0)\)`)),
      z(3, ANAL, "Punkt symetryczny względem prostej",
        R`<p>Znajdź punkt symetryczny do \(P=(4,1)\) względem prostej \(y=2x+3\).</p>`,
        reg(R`<p>Proste prostopadłe: \(a_1a_2=-1\). Punkt przecięcia jest środkiem odcinka \(PP'\).</p>`)
        + R`<h4>Krok 1. Prostopadła przez \(P\)</h4>\[y-1=-\frac12(x-4)\iff y=-\frac12x+3\]<h4>Krok 2. Przecięcie</h4>\[2x+3=-\frac12x+3\Rightarrow x=0,\ M=(0,3)\]<h4>Krok 3</h4>\[P'=(2\cdot0-4,\ 2\cdot3-1)=(-4,5)\]`
        + wyn(R`\(P'=(-4,5)\)`)),
    ]],
    ["Sprawdzian 4: bryły, kombinatoryka, prawdopodobieństwo", [
      z(4, STER, "Ostrosłup prawidłowy czworokątny",
        R`<p>W ostrosłupie prawidłowym czworokątnym krawędź podstawy ma \(6\), a krawędź boczna tworzy z podstawą kąt \(45^\circ\). Oblicz objętość i pole całkowite.</p>`,
        reg(R`<p>Spodek wysokości to środek kwadratu. Kąt krawędzi z podstawą leży między krawędzią a połową przekątnej. \(V=\frac13P_pH\).</p>`)
        + R`<h4>Krok 1</h4><p>Połowa przekątnej: \(3\sqrt2\). Kąt \(45^\circ\), więc \(H=3\sqrt2\).</p><h4>Krok 2</h4>\[V=\frac13\cdot36\cdot3\sqrt2=36\sqrt2\]<h4>Krok 3. Wysokość ściany</h4>\[h_b=\sqrt{H^2+3^2}=\sqrt{27}=3\sqrt3\]<h4>Krok 4</h4>\[P_c=36+4\cdot\frac12\cdot6\cdot3\sqrt3=36+36\sqrt3\]`
        + wyn(R`\(V=36\sqrt2,\ P_c=36+36\sqrt3\)`)),
      z(3, STER, "Stożek",
        R`<p>Tworząca stożka ma \(10\), a pole powierzchni bocznej \(60\pi\). Oblicz objętość.</p>`,
        reg(R`<p>\(P_b=\pi rl\), \(H^2+r^2=l^2\), \(V=\frac13\pi r^2H\).</p>`)
        + R`<h4>Krok 1</h4>\[\pi\cdot r\cdot10=60\pi\Rightarrow r=6\]<h4>Krok 2</h4>\[H=\sqrt{100-36}=8\]<h4>Krok 3</h4>\[V=\frac13\pi\cdot36\cdot8=96\pi\]`
        + wyn(R`\(96\pi\)`)),
      z(3, KOMB, "Liczby o różnych cyfrach",
        R`<p>Ile jest liczb czterocyfrowych o różnych cyfrach podzielnych przez \(5\)?</p>`,
        reg(R`<p>Liczba dzieli się przez 5, gdy kończy się na 0 albo 5. Reguła mnożenia i dodawania. Pierwsza cyfra różna od zera.</p>`)
        + R`<h4>Krok 1. Końcówka 0</h4>\[9\cdot8\cdot7=504\]<h4>Krok 2. Końcówka 5</h4><p>Pierwsza: nie 0, nie 5 (8 możliwości), potem 8 i 7.</p>\[8\cdot8\cdot7=448\]<h4>Krok 3</h4>\[504+448=952\]`
        + wyn(R`\(952\)`)),
      z(3, KOMB, "Prawdopodobieństwo warunkowe",
        R`<p>Rzucono dwa razy kostką i wiadomo, że wypadła co najmniej jedna szóstka. Jakie jest prawdopodobieństwo, że suma oczek wynosi co najmniej \(9\)?</p>`,
        reg(R`<p>\(P(A|B)=\dfrac{|A\cap B|}{|B|}\) przy jednakowo prawdopodobnych wynikach.</p>`)
        + R`<h4>Krok 1. \(B\)</h4><p>\(36-25=11\) wyników z co najmniej jedną szóstką.</p><h4>Krok 2. \(A\cap B\)</h4><p>\((6,3),(6,4),(6,5),(6,6),(3,6),(4,6),(5,6)\): \(7\) wyników.</p>`
        + wyn(R`\(\dfrac7{11}\)`)),
      z(3, KOMB, "Prawdopodobieństwo całkowite",
        R`<p>W urnie I są 4 kule białe i 6 czarnych, w urnie II 3 białe i 2 czarne. Losujemy kulę z urny I, wkładamy do II i losujemy z II. Oblicz prawdopodobieństwo wylosowania białej.</p>`,
        reg(R`<p>\(P(A)=P(A|B_1)P(B_1)+P(A|B_2)P(B_2)\).</p>`)
        + R`<h4>Krok 1</h4><p>\(P(B_1)=\frac4{10}\) (przełożono białą), \(P(B_2)=\frac6{10}\) (czarną).</p><h4>Krok 2</h4><p>\(P(A|B_1)=\frac46\), \(P(A|B_2)=\frac36\).</p><h4>Krok 3</h4>\[P(A)=\frac4{10}\cdot\frac46+\frac6{10}\cdot\frac36=\frac{17}{30}\]`
        + wyn(R`\(\dfrac{17}{30}\)`)),
      z(3, KOMB, "Schemat Bernoulliego",
        R`<p>Rzucamy kostką 5 razy. Jakie jest prawdopodobieństwo, że szóstka wypadnie dokładnie 2 razy?</p>`,
        reg(R`<p>\(P_n(k)=\binom nk p^k(1-p)^{n-k}\).</p>`)
        + R`<h4>Krok 1</h4><p>\(n=5,\ k=2,\ p=\frac16\).</p><h4>Krok 2</h4>\[\binom52\left(\frac16\right)^2\left(\frac56\right)^3=10\cdot\frac1{36}\cdot\frac{125}{216}=\frac{625}{3888}\]`
        + wyn(R`\(\dfrac{625}{3888}\)`)),
    ]],
    ["Sprawdzian 5: granice, pochodne, optymalizacja", [
      z(2, GRAN, "Granica ciągu",
        R`<p>Oblicz \(\displaystyle\lim_{n\to\infty}\frac{3n^2-n}{2-n^2}\).</p>`,
        reg(R`<p>Dzielimy licznik i mianownik przez najwyższą potęgę \(n\). \(\frac1n\to0\).</p>`)
        + R`\[\frac{3-\frac1n}{\frac2{n^2}-1}\to\frac{3}{-1}=-3\]` + wyn(R`\(-3\)`)),
      z(2, GRAN, "Granica funkcji (symbol 0/0)",
        R`<p>Oblicz \(\displaystyle\lim_{x\to2}\frac{x^3-8}{x^2-4}\).</p>`,
        reg(R`<p>\(a^3-b^3=(a-b)(a^2+ab+b^2)\), \(a^2-b^2=(a-b)(a+b)\).</p>`)
        + R`\[\frac{(x-2)(x^2+2x+4)}{(x-2)(x+2)}=\frac{x^2+2x+4}{x+2}\to\frac{12}{4}=3\]` + wyn(R`\(3\)`)),
      z(3, GRAN, "Styczna do wykresu",
        R`<p>Wyznacz styczną do wykresu \(f(x)=x^3-3x^2+2\) w punkcie o odciętej \(3\).</p>`,
        reg(R`<p>\(y=f'(x_0)(x-x_0)+f(x_0)\), \((x^n)'=nx^{n-1}\).</p>`)
        + R`<h4>Krok 1</h4>\[f(3)=2\]<h4>Krok 2</h4>\[f'(x)=3x^2-6x,\quad f'(3)=9\]<h4>Krok 3</h4>\[y=9(x-3)+2=9x-25\]`
        + wyn(R`\(y=9x-25\)`)),
      z(4, GRAN, "Ekstrema w przedziale",
        R`<p>Wyznacz najmniejszą i największą wartość \(f(x)=x^4-8x^2+3\) w przedziale \(\langle-1,3\rangle\).</p>`,
        reg(R`<p>Wartości skrajne są na końcach przedziału albo w punktach, gdzie \(f'(x)=0\).</p>`)
        + R`<h4>Krok 1</h4>\[f'(x)=4x^3-16x=4x(x-2)(x+2)\]<p>W przedziale: \(x=0\), \(x=2\).</p><h4>Krok 2</h4><p>\(f(-1)=-4,\ f(0)=3,\ f(2)=-13,\ f(3)=12\).</p>`
        + wyn(R`najmniejsza \(-13\), największa \(12\).`)),
      z(3, GRAN, "Liczba rozwiązań równania",
        R`<p>Wykaż, że równanie \(x^3+2x-5=0\) ma dokładnie jedno rozwiązanie i że leży ono w \((1,2)\).</p>`,
        reg(R`<p>Własność Darboux: funkcja ciągła o różnych znakach na końcach przedziału ma w nim miejsce zerowe. Funkcja rosnąca ma co najwyżej jedno.</p>`)
        + R`<h4>Krok 1. Istnienie</h4><p>\(f(1)=-2\lt0\), \(f(2)=7\gt0\), \(f\) ciągła.</p><h4>Krok 2. Jedyność</h4>\[f'(x)=3x^2+2\gt0\]<p>\(f\) jest rosnąca w całej dziedzinie.</p>`
        + wyn("co należało wykazać.")),
      z(5, GRAN, "Optymalizacja: najmniejsze pole trójkąta",
        R`<p>Przez punkt \((2,3)\) prowadzimy prostą przecinającą dodatnie półosie. Wyznacz ją tak, by trójkąt odcięty z I ćwiartki miał najmniejsze pole.</p>`,
        reg(R`<p>\(y-3=a(x-2)\), \(a\lt0\). Minimum: pochodna zeruje się i zmienia znak z minusa na plus.</p>`)
        + R`<h4>Krok 1</h4><p>Przecięcia z osiami: \((0,\,3-2a)\) i \(\left(2-\frac3a,\,0\right)\).</p><h4>Krok 2</h4>\[P(a)=\frac12\left(2-\frac3a\right)(3-2a)=\frac12\left(12-4a-\frac9a\right)\]<h4>Krok 3</h4>\[P'(a)=\frac12\left(-4+\frac9{a^2}\right)=0\iff a=-\frac32\]<p>Dla \(a\lt-\frac32\) \(P'\lt0\), dla \(a\in\left(-\frac32,0\right)\) \(P'\gt0\), więc minimum.</p><h4>Krok 4</h4>\[P\left(-\tfrac32\right)=12\]`
        + wyn(R`\(y=-\frac32x+6\), pole \(12\).`)),
    ]],
  ];
  return lista.map(([nazwa, zadania], i) => ({ id: `spr${i + 1}`, nazwa, zadania: zadania.map((x, j) => ({ nr: String(j + 1), ...x })) }));
})();

if (typeof module !== "undefined") module.exports = { SPRAWDZIANY };
