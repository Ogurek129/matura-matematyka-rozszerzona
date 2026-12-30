// Teoria od zera dla każdego działu + sprytne metody. Przykłady sprawdza tools/audyt/teoria.py.
const TEORIA = (() => {
  const R = String.raw;
  const reg = (t) => `<div class="rule">${t}</div>`;
  const h = (t) => `<h2>${t}</h2>`;
  const prz = (tytul, tresc) => `<div class="przyklad"><h4>Przykład: ${tytul}</h4>${tresc}</div>`;
  const bl = (...l) => `${h("Typowe błędy")}<ul>${l.map((x) => `<li>${x}</li>`).join("")}</ul>`;
  const metody = (...l) => h("Sprytne metody") + l.map(([t, x]) => `<div class="metoda"><h4>${t}</h4>${x}</div>`).join("");

  return {
    "Liczby, wyrażenia, logarytmy":
      h("O co chodzi")
      + R`<p>Ten dział to narzędzia: potęgi, pierwiastki, wzory skróconego mnożenia i logarytmy. Używasz ich w każdym innym dziale.</p>`
      + h("Potęgi i pierwiastki")
      + reg(R`<p>\[a^m a^n=a^{m+n},\quad\frac{a^m}{a^n}=a^{m-n},\quad(a^m)^n=a^{mn},\quad a^{-n}=\frac1{a^n},\quad a^{\frac mn}=\sqrt[n]{a^m}\]</p><p>\[\sqrt{x^2}=|x|\]</p>`)
      + h("Wzory skróconego mnożenia")
      + reg(R`<p>\[(a\pm b)^2=a^2\pm2ab+b^2,\qquad a^2-b^2=(a-b)(a+b)\]</p><p>\[(a\pm b)^3=a^3\pm3a^2b+3ab^2\pm b^3\]</p><p>\[a^3\pm b^3=(a\pm b)(a^2\mp ab+b^2)\]</p>`)
      + h("Logarytm")
      + R`<p>\(\log_ab\) to odpowiedź na pytanie: do której potęgi podnieść \(a\), żeby dostać \(b\). Czyli \(\log_ab=c\iff a^c=b\), przy \(a\gt0,\ a\ne1,\ b\gt0\).</p>`
      + reg(R`<p>\[\log_a(xy)=\log_ax+\log_ay,\quad\log_a\frac xy=\log_ax-\log_ay,\quad\log_ax^k=k\log_ax,\quad\log_ab=\frac{\log_cb}{\log_ca}\]</p>`)
      + prz("usuwanie niewymierności", R`<p>\(\dfrac{1}{\sqrt5-2}\). Mnożymy licznik i mianownik przez sprzężenie \(\sqrt5+2\), bo mianownik zamieni się w różnicę kwadratów:</p>\[\frac{\sqrt5+2}{5-4}=\sqrt5+2\]`)
      + prz("logarytm", R`<p>\(\log_2 12-\log_2 3=\log_2\frac{12}{3}=\log_2 4=2\).</p>`)
      + metody(
        ["Suma teleskopowa", R`<p>\(\dfrac1{k(k+1)}=\dfrac1k-\dfrac1{k+1}\). W długiej sumie środkowe składniki się skracają: \(\displaystyle\sum_{k=1}^{99}\frac1{k(k+1)}=1-\frac1{100}=\frac{99}{100}\).</p>`],
        ["Dowód nierówności przez kwadrat", R`<p>Przenieś wszystko na lewą stronę i zwiń w sumę kwadratów. Np. \(a^2+b^2\ge2ab\), bo to \((a-b)^2\ge0\).</p>`],
      )
      + bl(R`\((a+b)^2\ne a^2+b^2\).`, R`\(\sqrt{x^2}\) to \(|x|\), nie \(x\).`, R`\(\log(x+y)\ne\log x+\log y\).`),

    "Równania i nierówności":
      h("O co chodzi")
      + R`<p>Szukasz wszystkich liczb, które spełniają warunek. Zawsze zacznij od dziedziny (mianownik \(\ne0\), pod pierwiastkiem \(\ge0\), w logarytmie \(\gt0\)).</p>`
      + h("Kwadratowe i Viète")
      + reg(R`<p>\[\Delta=b^2-4ac,\qquad x=\frac{-b\pm\sqrt\Delta}{2a}\]</p><p>\[x_1+x_2=-\frac ba,\qquad x_1x_2=\frac ca,\qquad x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2\]</p>`)
      + R`<p><b>Zadanie z parametrem</b> zawsze robisz tak: 1) czy \(a\ne0\) (a jeśli \(a=0\), sprawdź osobno), 2) warunek na \(\Delta\), 3) warunek z treści przez Viète'a, 4) część wspólna.</p>`
      + h("Wartość bezwzględna")
      + R`<p>\(|x-p|\) to odległość liczby \(x\) od \(p\). \(|w|\lt r\iff -r\lt w\lt r\), a \(|w|\gt r\iff w\lt-r\lor w\gt r\). Przy kilku modułach dzielisz oś na przedziały.</p>`
      + h("Wielomiany i ułamki")
      + reg(R`<p>\(W(p)=0\iff(x-p)\) jest czynnikiem. Całkowite pierwiastki dzielą wyraz wolny (przy całkowitych współczynnikach). Znak iloczynu czytasz z „wężyka”.</p><p>\[\frac{L}{M}\ge0\iff L\cdot M\ge0\ \land\ M\ne0\]</p>`)
      + prz("parametr", R`<p>Dla jakich \(m\) równanie \(x^2-4x+m=0\) ma dwa różne pierwiastki dodatnie?</p><p>\(\Delta=16-4m\gt0\Rightarrow m\lt4\). Suma \(4\gt0\) zawsze. Iloczyn \(m\gt0\). Razem \(m\in(0,4)\).</p>`)
      + prz("wielomian", R`<p>\(x^3-2x^2-x+2\gt0\). Grupujemy: \(x^2(x-2)-(x-2)=(x-2)(x-1)(x+1)\gt0\). Z wężyka: \(x\in(-1,1)\cup(2,\infty)\).</p>`)
      + metody(
        ["Pierwiastki widać bez delty", R`<p>Gdy \(a+b+c=0\), pierwiastki to \(1\) i \(\frac ca\). Gdy \(a-b+c=0\), to \(-1\) i \(-\frac ca\). Np. \(3x^2-5x+2=0\): \(1\) i \(\frac23\).</p>`],
        ["Moduł jako odległość", R`<p>\(|x-1|+|x-5|\le6\): suma odległości od \(1\) i \(5\). Między nimi wynosi \(4\), zostaje \(2\) zapasu, po \(1\) na każdą stronę: \(x\in\langle0,6\rangle\). Bez rozpisywania przypadków (na maturze dopisz jedno zdanie z tym uzasadnieniem).</p>`],
        ["Równanie symetryczne", R`<p>Gdy współczynniki czytane od końca są takie same, podziel przez \(x^2\) i podstaw \(t=x+\frac1x\) (wtedy \(x^2+\frac1{x^2}=t^2-2\), oraz \(|t|\ge2\)).</p>`],
      )
      + bl("Mnożenie nierówności przez wyrażenie o nieznanym znaku.", "Zapomniana dziedzina.", R`Dzielenie przez \(x\) i gubienie rozwiązania \(x=0\).`),

    "Funkcje":
      h("O co chodzi")
      + R`<p>Funkcja przyporządkowuje każdemu \(x\) z dziedziny dokładnie jedno \(f(x)\). Pytania dotyczą: dziedziny, zbioru wartości, miejsc zerowych, monotoniczności i wykresu.</p>`
      + h("Przekształcenia wykresu")
      + reg(R`<p>\(f(x-p)+q\): przesunięcie o \([p,q]\). \(-f(x)\): odbicie względem osi \(Ox\). \(f(-x)\): względem \(Oy\). \(|f(x)|\): część spod osi \(Ox\) odbita do góry. \(f(|x|)\): prawa strona skopiowana symetrycznie na lewą.</p>`)
      + h("Funkcja kwadratowa")
      + reg(R`<p>\[f(x)=a(x-p)^2+q,\qquad p=-\frac{b}{2a},\qquad q=f(p)\]</p>`)
      + h("Funkcje homograficzna, wykładnicza, logarytmiczna")
      + R`<p>\(f(x)=\dfrac{k}{x-p}+q\) ma asymptoty \(x=p\), \(y=q\). \(a^x\) i \(\log_ax\) rosną dla \(a\gt1\), maleją dla \(0\lt a\lt1\); przy nierówności z \(a\lt1\) odwracasz znak.</p>`
      + prz("zbiór wartości", R`<p>\(f(x)=x^2-6x+11\) na \(\langle0,4\rangle\). Wierzchołek \(p=3\), \(f(3)=2\). Końce: \(f(0)=11\), \(f(4)=3\). Zbiór wartości \(\langle2,11\rangle\).</p>`)
      + metody(
        ["Parametr z wykresu", R`<p>„Ile rozwiązań ma \(f(x)=m\)?” Nie licz. Narysuj \(f\) i przesuwaj poziomą prostą \(y=m\), licząc punkty przecięcia.</p>`],
        ["Homograficzna bez dzielenia pisemnego", R`<p>W liczniku „dorabiasz” mianownik: \(\dfrac{2x+1}{x-3}=\dfrac{2(x-3)+7}{x-3}=2+\dfrac7{x-3}\).</p>`],
      )
      + bl(R`\(f(x-2)\) przesuwa w <b>prawo</b>, nie w lewo.`, "Liczenie tylko końców przedziału i pominięcie wierzchołka."),

    "Ciągi":
      h("O co chodzi")
      + R`<p>Ciąg to lista liczb \(a_1,a_2,\ldots\). Arytmetyczny: dodajesz wciąż \(r\). Geometryczny: mnożysz wciąż przez \(q\).</p>`
      + reg(R`<p><b>Arytmetyczny:</b> \[a_n=a_1+(n-1)r,\quad S_n=\frac{a_1+a_n}{2}n,\quad 2a_n=a_{n-1}+a_{n+1}\]</p><p><b>Geometryczny:</b> \[a_n=a_1q^{n-1},\quad S_n=a_1\frac{1-q^n}{1-q}\ (q\ne1),\quad a_n^2=a_{n-1}a_{n+1}\]</p><p><b>Szereg:</b> \[|q|\lt1\Rightarrow S=\frac{a_1}{1-q}\]</p>`)
      + h("Granica ciągu")
      + R`<p>Dzielisz licznik i mianownik przez najwyższą potęgę. \(\frac1n\to0\), \(q^n\to0\) dla \(|q|\lt1\).</p>`
      + prz("trzy wyrazy", R`<p>\(x,\ x+4,\ x+12\) geometryczny. \((x+4)^2=x(x+12)\Rightarrow8x+16=12x\Rightarrow x=4\). Ciąg \(4,8,16\).</p>`)
      + prz("ułamek okresowy", R`<p>\(0{,}(27)=\frac{27}{100}+\frac{27}{10000}+\ldots=\frac{0{,}27}{1-0{,}01}=\frac{27}{99}=\frac3{11}\).</p>`)
      + metody(
        ["Suma przez środkowy wyraz", R`<p>W ciągu arytmetycznym o nieparzystej liczbie wyrazów \(S_n=n\cdot a_{środk}\). Np. \(S_9=9a_5\).</p>`],
        ["Symetryczne oznaczenia", R`<p>Trzy wyrazy arytmetyczne pisz jako \(a-r,a,a+r\) (suma to \(3a\)), geometryczne jako \(\frac aq,a,aq\) (iloczyn to \(a^3\)). Jedna niewiadoma od razu znika.</p>`],
      )
      + bl(R`Brak sprawdzenia \(|q|\lt1\) przy szeregu.`, R`\(a_n=S_n-S_{n-1}\) działa dla \(n\ge2\), a \(a_1=S_1\) sprawdź osobno.`),

    "Trygonometria":
      h("O co chodzi")
      + R`<p>Na okręgu jednostkowym punkt o kącie \(x\) ma współrzędne \((\cos x,\sin x)\). Z tego wynika prawie wszystko: znaki w ćwiartkach, okresowość i rozwiązania równań.</p>`
      + reg(R`<p>\[\sin^2x+\cos^2x=1,\qquad\operatorname{tg}x=\frac{\sin x}{\cos x}\]</p><p>\[\sin2x=2\sin x\cos x,\qquad\cos2x=\cos^2x-\sin^2x=2\cos^2x-1=1-2\sin^2x\]</p><p>\[\sin(x\pm y)=\sin x\cos y\pm\cos x\sin y,\qquad\cos(x\pm y)=\cos x\cos y\mp\sin x\sin y\]</p>`)
      + R`<p>Wartości: \(\sin30^\circ=\frac12,\ \sin45^\circ=\frac{\sqrt2}2,\ \sin60^\circ=\frac{\sqrt3}2\). Cosinus czytasz w odwrotnej kolejności.</p>`
      + h("Równania podstawowe")
      + reg(R`<p>\(\sin x=\sin a\): \(x=a+2k\pi\) lub \(x=\pi-a+2k\pi\). \(\cos x=\cos a\): \(x=\pm a+2k\pi\). \(\operatorname{tg}x=\operatorname{tg}a\): \(x=a+k\pi\).</p>`)
      + prz("równanie kwadratowe", R`<p>\(2\sin^2x+\sin x-1=0\) w \(\langle0,2\pi\rangle\). \(t=\sin x\): \(t=\frac12\) lub \(t=-1\). Stąd \(x\in\{\frac\pi6,\frac{5\pi}6,\frac{3\pi}2\}\).</p>`)
      + metody(
        ["Kąt pomocniczy", R`<p>\(\sin x+\sqrt3\cos x=2\sin\left(x+\frac\pi3\right)\). Ogólnie \(a\sin x+b\cos x=\sqrt{a^2+b^2}\,\sin(x+\varphi)\). Od razu widać, że największa wartość to \(\sqrt{a^2+b^2}\).</p>`],
        ["Trójkąt zamiast jedynki", R`<p>Dane \(\sin\alpha=\frac35\): narysuj trójkąt 3, 4, 5, odczytaj wartości, a znak dobierz z ćwiartki.</p>`],
      )
      + bl("Dzielenie równania przez sinus lub cosinus i gubienie rozwiązań.", "Zgubiona druga rodzina rozwiązań sinusa.", R`Przy \(\sin2x\) najpierw rozwiąż dla \(2x\) w dwa razy szerszym przedziale.`),

    "Planimetria":
      h("O co chodzi")
      + R`<p>Figury płaskie. Zawsze najpierw duży rysunek z podpisanymi danymi, potem szukasz trójkąta, w którym znasz trzy rzeczy.</p>`
      + h("Trójkąt")
      + reg(R`<p>\[c^2=a^2+b^2-2ab\cos\gamma,\qquad\frac{a}{\sin\alpha}=2R\]</p><p>\[P=\tfrac12ah=\tfrac12ab\sin\gamma=\sqrt{s(s-a)(s-b)(s-c)}=rs=\frac{abc}{4R}\]</p><p>\(s\) to połowa obwodu.</p>`)
      + h("Podobieństwo, Tales, okręgi")
      + reg(R`<p>Skala \(k\): długości razy \(k\), pola razy \(k^2\). Kąt wpisany to połowa środkowego opartego na tym samym łuku. Czworokąt wpisany: przeciwległe kąty dają \(180^\circ\). Opisany: \(a+c=b+d\). Dwusieczna dzieli bok w stosunku boków przyległych. Środkowe przecinają się w stosunku \(2:1\).</p>`)
      + prz("cosinusy", R`<p>Boki \(3,5\), kąt \(120^\circ\): \(c^2=9+25-30\cdot(-\frac12)=49\), \(c=7\).</p>`)
      + h("Jak pisać dowód")
      + R`<p>1) Nazwij kąty literami. 2) Zapisz, z czego wynika każda równość. 3) Szukaj trójkątów podobnych albo przystających. 4) Zakończ zdaniem „co należało wykazać”.</p>`
      + metody(
        ["Pole na dwa sposoby", R`<p>Szukasz wysokości lub promienia? Policz pole raz tak, raz inaczej i porównaj. Np. w trójkącie prostokątnym \(ab=ch\).</p>`],
        ["Wrzuć figurę w układ współrzędnych", R`<p>Kwadrat, prostokąt, trapez prostokątny: wierzchołek w \((0,0)\), boki na osiach. Dowód o prostopadłości zamienia się w liczenie iloczynu skalarnego.</p>`],
      )
      + bl("Zakładanie czegoś z rysunku, czego nie ma w treści.", R`Sinus nie odróżnia kąta ostrego od rozwartego: sprawdź cosinusem.`),

    "Geometria analityczna":
      h("O co chodzi")
      + R`<p>Geometria liczona na współrzędnych: punkty, proste, okręgi.</p>`
      + reg(R`<p>\[|AB|=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2},\qquad S=\left(\tfrac{x_A+x_B}2,\tfrac{y_A+y_B}2\right)\]</p><p>Prosta: \(y=ax+b\) lub \(Ax+By+C=0\). Równoległe: \(a_1=a_2\). Prostopadłe: \(a_1a_2=-1\).</p><p>\[d=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}},\qquad(x-a)^2+(y-b)^2=r^2\]</p><p>Wektory prostopadłe: \(u_1v_1+u_2v_2=0\).</p>`)
      + prz("środek i promień", R`<p>\(x^2+y^2-6x+4y-12=0\). Zwijamy: \((x-3)^2+(y+2)^2=25\). Środek \((3,-2)\), promień \(5\).</p>`)
      + h("Położenie prostej i okręgu")
      + R`<p>Licz \(d\) od środka do prostej: \(d\lt r\) dwa punkty, \(d=r\) styczna, \(d\gt r\) brak.</p>`
      + metody(
        ["Pole trójkąta z wyznacznika", R`<p>Dla wektorów \(\vec{AB}=[u_1,u_2]\), \(\vec{AC}=[v_1,v_2]\): \(P=\frac12|u_1v_2-u_2v_1|\). Bez wysokości i długości. Np. \((0,0),(4,0),(1,3)\): \(P=6\).</p>`],
        ["Długość cięciwy", R`<p>Nie szukaj punktów przecięcia: \(|AB|=2\sqrt{r^2-d^2}\).</p>`],
      )
      + bl(R`Środek \((x+3)^2\) to \(-3\), nie \(3\).`, "Proste pionowe nie mają współczynnika kierunkowego."),

    "Stereometria":
      h("O co chodzi")
      + R`<p>Bryły. Trik na cały dział: znajdź w bryle właściwy trójkąt prostokątny i narysuj go osobno.</p>`
      + reg(R`<p>\[V_{gran}=P_pH,\qquad V_{ostr}=\tfrac13P_pH\]</p><p>Walec: \(V=\pi r^2H,\ P_b=2\pi rH\). Stożek: \(V=\frac13\pi r^2H,\ P_b=\pi rl\). Kula: \(V=\frac43\pi r^3,\ P=4\pi r^2\).</p><p>Sześcian: przekątna \(a\sqrt3\). Czworościan foremny: \(H=\frac{a\sqrt6}3,\ V=\frac{a^3\sqrt2}{12}\).</p>`)
      + h("Kąty")
      + R`<p>Kąt prostej z płaszczyzną: między prostą a jej rzutem. Kąt między ścianami: między dwoma odcinkami, z których każdy leży w innej ścianie i jest prostopadły do wspólnej krawędzi.</p>`
      + prz("przekątna", R`<p>Prostopadłościan \(3\times4\times12\): \(d=\sqrt{9+16+144}=13\).</p>`)
      + metody(
        ["Odległość z objętości", R`<p>Odległość wierzchołka od ściany: policz objętość dwa razy, z dwiema różnymi podstawami, i porównaj. \(h=\dfrac{3V}{P_{ściany}}\).</p>`],
        ["Skala w bryłach", R`<p>Mały ostrosłup odcięty płaszczyzną równoległą do podstawy jest podobny: pola w skali \(k^2\), objętości \(k^3\). Połowa wysokości to \(\frac18\) objętości.</p>`],
      )
      + bl(R`Zapomniane \(\frac13\) przy ostrosłupie.`, "Kąt krawędzi bocznej pomylony z kątem ściany bocznej."),

    "Kombinatoryka i prawdopodobieństwo":
      h("O co chodzi")
      + R`<p>Liczysz, na ile sposobów coś może się stać. Pytaj zawsze: czy kolejność ma znaczenie i czy wolno powtarzać.</p>`
      + reg(R`<p>Reguła mnożenia („i”), reguła dodawania („albo”).</p><p>\(n!\) ustawień. Z powtórzeniami: \(n^k\). Bez powtórzeń z kolejnością: \(\frac{n!}{(n-k)!}\). Bez kolejności: \(\binom nk=\frac{n!}{k!(n-k)!}\).</p>`)
      + reg(R`<p>\[P(A)=\frac{|A|}{|\Omega|},\quad P(A\cup B)=P(A)+P(B)-P(A\cap B),\quad P(A|B)=\frac{P(A\cap B)}{P(B)}\]</p><p>Całkowite: \(P(A)=\sum P(A|B_i)P(B_i)\). Bayes: \(P(B_i|A)=\frac{P(A|B_i)P(B_i)}{P(A)}\). Bernoulli: \(\binom nk p^k(1-p)^{n-k}\).</p>`)
      + prz("drużyna", R`<p>Z 10 osób wybieramy 3: \(\binom{10}3=120\). Gdy role są różne (kapitan, bramkarz, rezerwowy): \(10\cdot9\cdot8=720\).</p>`)
      + metody(
        ["Zdarzenie przeciwne", R`<p>„Co najmniej jeden” liczysz jako \(1-P(\text{żaden})\). Co najmniej jedna szóstka w 3 rzutach: \(1-\left(\frac56\right)^3=\frac{91}{216}\).</p>`],
        ["Sklejanie i wstawianie", R`<p>Dwie osoby mają stać obok siebie: sklej je w jedną i pomnóż przez 2. Mają nie stać obok: ustaw resztę i wstaw je w przerwy.</p>`],
      )
      + bl("Liczenie tego samego układu kilka razy.", "Zero na pierwszym miejscu liczby.", R`Inna \(\Omega\) w liczniku i mianowniku (raz z kolejnością, raz bez).`),

    "Analiza: granice i pochodne":
      h("O co chodzi")
      + R`<p>Granica mówi, do czego zbliża się funkcja. Pochodna to nachylenie wykresu: dodatnia oznacza, że funkcja rośnie, ujemna, że maleje.</p>`
      + h("Granice")
      + R`<p>Najpierw podstaw. Gdy wychodzi \(\frac00\): rozłóż i skróć albo pomnóż przez sprzężenie. Gdy \(\frac{\infty}{\infty}\): podziel przez najwyższą potęgę. Gdy \(\frac{5}{0}\): sprawdź znak mianownika z lewej i prawej.</p>`
      + h("Pochodne")
      + reg(R`<p>\[(x^n)'=nx^{n-1},\quad(\sqrt x)'=\frac1{2\sqrt x},\quad(fg)'=f'g+fg',\quad\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}\]</p><p>Złożenie: \((f(g(x)))'=f'(g(x))\cdot g'(x)\). Styczna: \(y=f'(x_0)(x-x_0)+f(x_0)\).</p>`)
      + h("Optymalizacja w 5 krokach")
      + R`<p>1) Wzór na to, co ma być największe lub najmniejsze. 2) Jedna zmienna. 3) Dziedzina. 4) Pochodna i jej znak. 5) Odpowiedź z uzasadnieniem, dlaczego to maksimum lub minimum (za sam \(f'=0\) tracisz punkty).</p>`
      + prz("ekstremum", R`<p>Prostokąt o obwodzie 20 z największym polem: \(P(x)=x(10-x)\), \(x\in(0,10)\), \(P'=10-2x\). Zmiana znaku z \(+\) na \(-\) w \(x=5\): maksimum \(25\).</p>`)
      + metody(
        ["Średnie jako skrót i kontrola", R`<p>Dla \(a,b\gt0\): \(a+b\ge2\sqrt{ab}\), równość gdy \(a=b\). Np. \(x+\frac9x\ge6\), minimum w \(x=3\), bez pochodnej.</p>`],
        ["Styczność przez deltę", R`<p>Prosta styczna do paraboli ma z nią jeden punkt wspólny: przyrównaj i żądaj \(\Delta=0\).</p>`],
        ["de l'Hôpital tylko do sprawdzenia", R`<p>Dla \(\frac00\) granica ilorazu pochodnych często daje wynik od razu. Nie ma go w wymaganiach, więc w rozwiązaniu rozłóż na czynniki, a tym sprawdź wynik.</p>`],
      )
      + bl(R`\((fg)'\ne f'g'\).`, "Brak dziedziny w optymalizacji.", R`\(f'(x_0)=0\) bez zmiany znaku to nie ekstremum.`),
  };
})();

if (typeof module !== "undefined") module.exports = { TEORIA };
