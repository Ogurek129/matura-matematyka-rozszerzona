const widok = document.getElementById("widok");
const wyborFiltra = document.getElementById("filtr");
const ukryjUmiem = document.getElementById("ukryj");
const bezRuchu = matchMedia("(prefers-reduced-motion: reduce)");

function czytaj(klucz, domyslnie) {
  try { return JSON.parse(localStorage.getItem(klucz)) ?? domyslnie; } catch { return domyslnie; }
}
function zapisz(klucz, wartosc) {
  try { localStorage.setItem(klucz, JSON.stringify(wartosc)); } catch { alert("Nie udało się zapisać postępu w przeglądarce."); }
}

let postep = czytaj("postep", {}); // "idArkusza#nr" -> { zrobione, umiem }
let arkusze = [];
const szczegoly = new Map(); // idArkusza -> treści i rozwiązania

const el = (tag, atrybuty = {}, ...dzieci) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(atrybuty)) k.startsWith("on") ? e.addEventListener(k.slice(2), v) : e.setAttribute(k, v);
  e.append(...dzieci.filter((d) => d != null));
  return e;
};
const klucz = (a, z) => `${a.id}#${z.nr}`;
const adres = (strona, nazwa) => `#/${strona}/${encodeURIComponent(nazwa)}`;
const pdfy = (a) => el("p", { class: "pdfy" }, ...a.pdf.map((p) => el("a", { href: p.url, target: "_blank", rel: "noopener" }, p.nazwa)));
const tor = (procent) => el("div", { class: "tor" }, el("i", { style: `--w:${procent}%` }));
const ile = (pary, pole) => pary.filter(({ a, z }) => postep[klucz(a, z)]?.[pole]).length;

// Każdy dział ma swój kolor (odcień HSL). Kolejność kluczy = kolejność nauki działów.
const ODCIENIE = {
  "Liczby, wyrażenia, logarytmy": 250, "Równania i nierówności": 210, "Funkcje": 185, "Ciągi": 150,
  "Trygonometria": 95, "Planimetria": 38, "Geometria analityczna": 18, "Stereometria": 350,
  "Kombinatoryka i prawdopodobieństwo": 315, "Analiza: granice i pochodne": 280,
};
const DZIALY = Object.keys(ODCIENIE);

function wczytajSkrypt(src) {
  return new Promise((ok, blad) => {
    document.head.append(el("script", { src, onload: ok, onerror: () => blad(new Error(`nie wczytał się plik ${src}`)) }));
  });
}

async function pobierzSzczegoly(a) {
  if (!a.rozwiazane) return {}; // ten arkusz nie ma jeszcze rozwiązań
  if (!szczegoly.has(a.id)) {
    szczegoly.set(a.id, wczytajSkrypt(`data/${a.id}.js`).then(() => DANE[a.id]).catch((e) => { szczegoly.delete(a.id); throw e; }));
  }
  return szczegoly.get(a.id);
}

function odswiezPostep() {
  const pary = filtruj(arkusze, wyborFiltra.value).flatMap((a) => a.zadania.map((z) => ({ a, z })));
  const umiem = ile(pary, "umiem");
  const procent = pary.length ? (100 * umiem) / pary.length : 0;
  document.getElementById("pierscien").style.setProperty("--p", umiem ? Math.max(1, procent) : 0);
  document.getElementById("procent-calosc").textContent = umiem && procent < 1 ? "<1%" : `${Math.round(procent)}%`;
  document.getElementById("ile-umiem").textContent = umiem;
  document.getElementById("ile-zrobione").textContent = ile(pary, "zrobione");
  document.getElementById("ile-nie").textContent = ile(pary, "nie");
}

function konfetti(x, y) {
  if (bezRuchu.matches) return;
  for (let i = 0; i < 24; i++) {
    const k = el("i", { class: "konfetti", style: `left:${x}px;top:${y}px;background:hsl(${i * 47} 85% 60%)` });
    document.body.append(k);
    const kat = (Math.PI * 2 * i) / 24;
    const moc = 60 + Math.random() * 80;
    k.animate(
      [{ transform: "none", opacity: 1 }, { transform: `translate(${Math.cos(kat) * moc}px, ${Math.sin(kat) * moc + 90}px) rotate(${Math.random() * 720}deg)`, opacity: 0 }],
      { duration: 800 + Math.random() * 400, easing: "cubic-bezier(.15,.7,.3,1)" },
    ).onfinish = () => k.remove();
  }
}

function przyciski(k, artykul) {
  const lista = [["zrobione", "Zrobione"], ["umiem", "Umiem"], ["pomoc", "Umiem z rozwiązaniem"], ["nie", "Nie umiem"]]
    .map(([pole, tekst]) => el("button", { type: "button", "data-pole": pole }, tekst));
  const pokaz = () => {
    for (const b of lista) b.setAttribute("aria-pressed", String(!!postep[k]?.[b.dataset.pole]));
    artykul.dataset.ocena = ocena(postep[k]);
  };
  for (const b of lista) b.addEventListener("click", () => {
    const pole = b.dataset.pole;
    postep[k] = { ...przelacz(postep[k], pole), t: Date.now() };
    pokaz();
    zapisz("postep", postep);
    odswiezPostep();
    zaplanujSynchro();
    if (pole === "umiem" && postep[k].umiem) {
      const r = b.getBoundingClientRect();
      konfetti(r.x + r.width / 2, r.y);
    }
  });
  pokaz();
  return el("div", { class: "przyciski" }, ...lista);
}

// Wzory składamy dopiero, gdy karta zbliża się do ekranu, a rozwiązanie po otwarciu:
// składanie całego działu naraz zacina telefon.
let skladanie = Promise.resolve();
function sklad(e) {
  skladanie = skladanie
    .then(() => window.MathJax?.startup?.promise)
    .then(() => (e.isConnected ? window.MathJax?.typesetPromise?.([e]) : null))
    .catch(console.error);
}
const blisko = new IntersectionObserver((wpisy) => {
  for (const w of wpisy) {
    if (!w.isIntersecting) continue;
    blisko.unobserve(w.target);
    sklad(w.target);
  }
}, { rootMargin: "600px" });

function rozwiazanie(html) {
  const srodek = el("div", { class: "rozwiazanie" });
  const calosc = el("details", {}, el("summary", {}, "Rozwiązanie krok po kroku"), srodek);
  calosc.addEventListener("toggle", () => {
    if (!calosc.open || srodek.firstChild) return;
    srodek.innerHTML = html;
    sklad(srodek);
  });
  return calosc;
}

async function karta(a, z) {
  const s = (await pobierzSzczegoly(a))[z.nr] || {};
  const k = klucz(a, z);
  const tresc = el("div", { class: "tresc" });
  tresc.innerHTML = s.tresc || "<p><i>Treść zadania jest w arkuszu PDF (link niżej).</i></p>";
  let rozw;
  if (s.rozw) {
    rozw = rozwiazanie(s.rozw);
  } else {
    rozw = el("p", { class: "brak" }, "Rozwiązanie jeszcze nie jest dodane.");
  }
  const artykul = el("article", { class: "zadanie", style: `--h:${ODCIENIE[z.dzial]}` },
    el("header", {}, el("h3", {}, `Zadanie ${z.nr}`), z.pkt ? el("span", { class: "tag" }, `${z.pkt} pkt`) : null, s.rozw ? el("span", { class: "tag ok" }, "z rozwiązaniem") : null),
    el("p", { class: "meta" }, el("a", { href: a.adres || `#/arkusz/${a.id}` }, a.nazwa), ` · ${z.dzial} · ${z.typ}`),
    z.poza ? el("p", { class: "poza" }, "Poza obecnymi wymaganiami maturalnymi.") : null,
    tresc,
    a.pdf.length ? pdfy(a) : null,
    rozw,
  );
  artykul.append(przyciski(k, artykul));
  return artykul;
}

async function listaZadan(pary, priorytetNaGorze = true) {
  const widoczne = ukryjUmiem.checked ? pary.filter(({ a, z }) => !postep[klucz(a, z)]?.umiem) : pary;
  // najpierw priorytety (poza widokiem arkusza), potem arkusze z rozwiązaniami, od najnowszych
  const priorytet = ({ a, z }) => (priorytetNaGorze ? waga(postep[klucz(a, z)]) : 0);
  const posortowane = [...widoczne].sort((x, y) => priorytet(x) - priorytet(y) || (y.a.rozwiazane > 0) - (x.a.rozwiazane > 0) || y.a.rok - x.a.rok);
  const karty = await Promise.all(posortowane.map(({ a, z }) => karta(a, z)));
  return karty.length ? el("div", { class: "zadania" }, ...karty) : el("p", { class: "pusto" }, "Nic tu nie zostało. Wszystko umiesz albo zakres jest pusty.");
}

function kafel({ href, h, i, klasa = "" }, ...dzieci) {
  const a = el("a", { href, class: `kafel ${klasa}`, style: `--h:${h}` }, ...dzieci);
  a.addEventListener("pointermove", (e) => {
    const r = a.getBoundingClientRect();
    a.style.setProperty("--x", `${e.clientX - r.x}px`);
    a.style.setProperty("--y", `${e.clientY - r.y}px`);
  });
  return el("li", { class: "wejscie", style: `--i:${Math.min(i, 20)}` }, a);
}

function kafelStat(s, strona, i) {
  const priorytet = ile(s.zadania, "nie");
  const numer = strona === "dzialy" ? `${DZIALY.indexOf(s.nazwa) + 1}. ` : "";
  return kafel({ href: adres(strona === "dzialy" ? "dzial" : "typ", s.nazwa), h: ODCIENIE[s.dzial], i, klasa: priorytet ? "priorytet" : "" },
    el("div", { class: "wiersz-gora" }, el("span", { class: "duzy" }, `${s.procent}%`), strona === "typy" && s.procent >= 70 ? el("span", { class: "tag hit" }, "pewniak") : null),
    el("span", { class: "nazwa" }, numer + s.nazwa),
    priorytet ? el("div", {}, el("span", { class: "tag pilne" }, `priorytet: ${priorytet}`)) : null,
    el("small", {}, `w ${s.ile} z ${s.z} arkuszy · zadań: ${s.zadania.length}`),
    el("small", {}, `około ${s.udzial}% punktów arkusza`),
    el("small", {}, `umiem ${ile(s.zadania, "umiem")} · z rozwiązaniem ${ile(s.zadania, "pomoc")} · zrobione ${ile(s.zadania, "zrobione")}`),
    tor(s.procent),
  );
}

const siatkaStat = (lista, strona) => el("ul", { class: "siatka" }, ...lista.map((s, i) => kafelStat(s, strona, i)));

function liczba(wartosc, opis) {
  const b = el("b", {}, String(wartosc));
  if (!bezRuchu.matches) {
    const start = performance.now();
    const krok = (t) => {
      const p = Math.min(1, (t - start) / 700);
      b.textContent = Math.round(wartosc * (1 - (1 - p) ** 3));
      if (p < 1) requestAnimationFrame(krok);
    };
    requestAnimationFrame(krok);
  }
  return el("div", { class: "liczba" }, b, el("span", {}, opis));
}

function szukajka(podpowiedz) {
  const pole = el("input", { class: "szukaj", type: "search", placeholder: podpowiedz, "aria-label": podpowiedz });
  pole.addEventListener("input", () => {
    const fraza = pole.value.trim().toLocaleLowerCase("pl");
    for (const li of widok.querySelectorAll(".siatka > li")) li.hidden = !li.textContent.toLocaleLowerCase("pl").includes(fraza);
  });
  return el("div", { class: "pasek-narzedzi" }, pole);
}

function stronaArkuszy(lista) {
  const cke = "https://cke.gov.pl/images/_EGZAMIN_MATURALNY_OD_2023/Informatory/";
  const lata = [...new Set(lista.map((a) => a.rok))].sort((x, y) => y - x);
  return [
    el("h1", {}, "Arkusze"),
    el("p", { class: "podtytul" }, "Matury, próbne i arkusze przykładowe. Rozwiązania krok po kroku dochodzą od najnowszych."),
    el("div", { class: "liczby" },
      liczba(lista.length, "arkuszy"),
      liczba(lista.reduce((n, a) => n + a.zadania.length, 0), "zadań"),
      liczba(lista.reduce((n, a) => n + a.rozwiazane, 0), "z rozwiązaniem"),
    ),
    el("p", { class: "pdfy" },
      el("a", { href: `${cke}2024/Informator_EM2024_matematyka_pr.pdf`, target: "_blank", rel: "noopener" }, "Informator CKE (rozszerzona)"),
      el("a", { href: `${cke}wybrane_wzory_matematyczne_EM2023.pdf`, target: "_blank", rel: "noopener" }, "Karta wzorów CKE"),
    ),
    szukajka("Szukaj arkusza, np. 2025 albo próbna"),
    ...lata.flatMap((rok) => [
      el("h2", {}, String(rok)),
      el("ul", { class: "siatka" }, ...lista.filter((a) => a.rok === rok).map((a, i) => {
        const pary = a.zadania.map((z) => ({ a, z }));
        const zrobione = ile(pary, "zrobione");
        return kafel({ href: `#/arkusz/${a.id}`, h: a.formula === "2023" ? 250 : a.formula === "2015" ? 200 : 28, i },
          el("span", { class: "nazwa" }, a.nazwa),
          el("div", {}, a.rozwiazane ? el("span", { class: "tag ok" }, `rozwiązania: ${a.rozwiazane}`) : el("span", { class: "tag" }, a.zadania.length ? "bez rozwiązań" : "tylko PDF")),
          el("small", {}, a.zadania.length ? `zrobione ${zrobione} z ${a.zadania.length}` : "otwórz, żeby pobrać"),
          tor(a.zadania.length ? (100 * zrobione) / a.zadania.length : 0),
        );
      })),
    ]),
  ];
}

function stronaDzialow(lista) {
  const sortowanie = el("select", { "aria-label": "Kolejność działów" },
    el("option", { value: "nauka" }, "Kolejność nauki (od podstaw)"),
    el("option", { value: "punkty" }, "Najwięcej punktów na maturze"),
    el("option", { value: "priorytet" }, "Najwięcej priorytetów"));
  sortowanie.value = czytaj("dzialy", "nauka");
  sortowanie.addEventListener("change", () => { zapisz("dzialy", sortowanie.value); odswiez(); });
  const nauka = (x, y) => DZIALY.indexOf(x.nazwa) - DZIALY.indexOf(y.nazwa);
  const porzadki = { nauka, punkty: (x, y) => y.udzial - x.udzial, priorytet: (x, y) => ile(y.zadania, "nie") - ile(x.zadania, "nie") || nauka(x, y) };
  return [el("div", { class: "pasek-narzedzi" }, sortowanie), siatkaStat(statystyki(lista, "dzial").sort(porzadki[sortowanie.value] || nauka), "dzialy")];
}

// Własne sprawdziany udają arkusze, żeby korzystać z tych samych kart i ocen.
const sprawdziany = SPRAWDZIANY.map((s) => {
  szczegoly.set(s.id, Promise.resolve(Object.fromEntries(s.zadania.map((z) => [z.nr, z]))));
  return { ...s, pdf: [], rozwiazane: s.zadania.length, adres: `#/sprawdzian/${s.id}` };
});

function stronaSprawdzianow() {
  return [
    el("h1", {}, "Sprawdziany"),
    el("p", { class: "podtytul" }, "Pięć sprawdzianów ułożonych dla tej strony, od podstaw. Rozwiąż na kartce, potem otwórz rozwiązanie. To nie są arkusze CKE."),
    el("ul", { class: "siatka" }, ...sprawdziany.map((s, i) => {
      const pary = s.zadania.map((z) => ({ a: s, z }));
      const zrobione = ile(pary, "zrobione");
      return kafel({ href: s.adres, h: 250 - i * 40, i },
        el("span", { class: "nazwa" }, s.nazwa),
        el("small", {}, `zadań: ${s.zadania.length} · punktów: ${s.zadania.reduce((n, z) => n + z.pkt, 0)}`),
        el("small", {}, `zrobione ${zrobione} z ${s.zadania.length} · nie umiem: ${ile(pary, "nie")}`),
        tor((100 * zrobione) / s.zadania.length),
      );
    })),
  ];
}

function kartaLosowa(z) {
  const tresc = el("div", { class: "tresc" });
  tresc.innerHTML = z.tresc;
  return el("article", { class: "zadanie", style: `--h:${ODCIENIE[z.dzial]}` },
    el("header", {}, el("h3", {}, z.typ), el("span", { class: "tag" }, `${z.pkt} pkt`)),
    el("p", { class: "meta" }, z.dzial),
    tresc,
    rozwiazanie(z.rozw),
  );
}

function stronaGeneratora() {
  const dzial = el("select", { "aria-label": "Dział" }, el("option", { value: "" }, "Wszystkie działy"),
    ...DZIALY.map((d, i) => el("option", { value: d }, `${i + 1}. ${d}`)));
  dzial.value = czytaj("losujDzial", "");
  const pole = el("div", { class: "zadania" });
  const losuj = () => {
    zapisz("losujDzial", dzial.value);
    pole.replaceChildren(kartaLosowa(losujZadanie(dzial.value)));
    sklad(pole);
  };
  dzial.addEventListener("change", losuj);
  pole.append(kartaLosowa(losujZadanie(dzial.value)));
  return [
    el("h1", {}, "Generator"),
    el("p", { class: "podtytul" }, `${SZABLONY.length} typów zadań z losowanymi liczbami. Za każdym razem nowe dane i nowe rozwiązanie.`),
    el("div", { class: "pasek-narzedzi" }, dzial, el("button", { type: "button", class: "losuj", onclick: losuj }, "Losuj nowe zadanie")),
    pole,
  ];
}

// Synchronizacja między urządzeniami (synchro.js).
let token = czytaj("token", "");
let stanSynchro = token ? "Jeszcze nie zsynchronizowano." : "Wyłączona: wklej token.";
let czekaSynchro;
let kolejkaSynchro = Promise.resolve();

function pokazStan(tekst) {
  stanSynchro = tekst;
  for (const e of document.querySelectorAll(".stan-synchro")) e.textContent = tekst;
}

// jedna synchronizacja naraz, żeby dwie nie nadpisały sobie gista
function synchroTeraz(przerysuj) {
  return (kolejkaSynchro = kolejkaSynchro.then(async () => {
    if (!token) return;
    pokazStan("Synchronizuję…");
    try {
      const razem = await synchronizuj(token, postep);
      const inne = JSON.stringify(razem) !== JSON.stringify(postep);
      postep = scal(razem, postep); // kliknięcia z czasu synchronizacji nie giną
      zapisz("postep", postep);
      pokazStan(`Zsynchronizowano ${new Date().toLocaleTimeString("pl")}.`);
      if (inne && przerysuj) odswiez();
    } catch (e) {
      pokazStan(`Błąd synchronizacji: ${e.message}`);
    }
  }));
}

function zaplanujSynchro() {
  clearTimeout(czekaSynchro);
  czekaSynchro = setTimeout(() => synchroTeraz(false), 1500);
}

function stronaSynchro() {
  const pole = el("input", { type: "password", class: "szukaj", placeholder: "Wklej token z GitHuba", "aria-label": "Token GitHub", autocomplete: "off" });
  const wlacz = () => {
    token = pole.value.trim();
    if (!token) return;
    zapisz("token", token);
    pole.value = "";
    synchroTeraz(true);
  };
  const wylacz = () => {
    token = "";
    zapisz("token", "");
    pokazStan("Wyłączona: token usunięty z tej przeglądarki.");
  };
  return [
    el("h1", {}, "Synchronizacja"),
    el("p", { class: "podtytul" }, "Oceny zapisują się w prywatnym giście na Twoim koncie GitHub i łączą się między urządzeniami. Na każdym urządzeniu wklejasz token raz."),
    el("ol", {},
      el("li", {}, "Otwórz ", el("a", { href: "https://github.com/settings/personal-access-tokens/new", target: "_blank", rel: "noopener" }, "GitHub: nowy token (fine-grained)"), "."),
      el("li", {}, "Nazwa dowolna, np. matura. Ustaw datę ważności."),
      el("li", {}, "W „Account permissions” ustaw „Gists” na „Read and write”. Nic więcej nie zaznaczaj."),
      el("li", {}, "Kliknij „Generate token”, skopiuj i wklej poniżej.")),
    el("div", { class: "pasek-narzedzi" }, pole, el("button", { type: "button", class: "losuj", onclick: wlacz }, "Włącz")),
    el("p", { class: "stan-synchro", role: "status" }, stanSynchro),
    el("div", { class: "pasek-narzedzi" },
      el("button", { type: "button", class: "motyw", onclick: () => synchroTeraz(true) }, "Synchronizuj teraz"),
      el("button", { type: "button", class: "motyw", onclick: wylacz }, "Wyłącz na tym urządzeniu")),
    el("p", { class: "brak" }, "Token daje dostęp do Twoich gistów. Nie wklejaj go na cudzym komputerze i nikomu go nie wysyłaj."),
  ];
}

function stronaTeorii(dzial) {
  const tresc = el("div", { class: "teoria rozwiazanie", style: `--h:${ODCIENIE[dzial]}` });
  tresc.innerHTML = TEORIA[dzial];
  const cwicz = () => { zapisz("losujDzial", dzial); location.hash = "#/generator"; };
  return [
    wstecz(adres("dzial", dzial), dzial),
    el("h1", {}, `Teoria: ${dzial}`),
    tresc,
    el("div", { class: "pasek-narzedzi" },
      el("button", { type: "button", class: "losuj", onclick: cwicz }, "Poćwicz na generatorze"),
      el("a", { class: "teoria-link", href: adres("dzial", dzial) }, "Zadania z arkuszy")),
  ];
}

const OPIS_PROCENTOW = "Procent mówi, w ilu arkuszach z wybranego zakresu było takie zadanie. To statystyka z przeszłości, nie gwarancja.";
const wstecz = (href, tekst) => el("a", { class: "wstecz", href }, `← ${tekst}`);

async function zbuduj(strona, param) {
  const lista = filtruj(arkusze, wyborFiltra.value);
  if (strona === "arkusz") {
    const a = arkusze.find((x) => x.id === param);
    if (!a) return [el("p", { class: "pusto" }, "Nie ma takiego arkusza.")];
    return [wstecz("#/arkusze", "Arkusze"), el("h1", {}, a.nazwa), pdfy(a), await listaZadan(a.zadania.map((z) => ({ a, z })), false)];
  }
  if (strona === "dzialy") {
    return [el("h1", {}, "Działy"), el("p", { class: "podtytul" }, OPIS_PROCENTOW), ...stronaDzialow(lista)];
  }
  if (strona === "dzial") {
    const typy = statystyki(lista, "typ").filter((s) => s.dzial === param);
    const s = statystyki(lista, "dzial").find((x) => x.nazwa === param);
    return [wstecz("#/dzialy", "Działy"), el("h1", {}, param), TEORIA[param] ? el("a", { class: "teoria-link", href: adres("teoria", param) }, "Naucz się: teoria i sprytne metody") : null, el("h2", {}, "Typy zadań"), siatkaStat(typy, "typy"),
      el("h2", {}, `Wszystkie zadania (${s ? s.zadania.length : 0})`), await listaZadan(s ? s.zadania : [])];
  }
  if (strona === "pewniaczki") {
    return [el("h1", {}, "Pewniaczki"), el("p", { class: "podtytul" }, `Typy zadań od najczęstszego. ${OPIS_PROCENTOW}`),
      szukajka("Szukaj typu, np. ciąg albo okrąg"), siatkaStat(statystyki(lista, "typ"), "typy")];
  }
  if (strona === "typ") {
    const s = statystyki(lista, "typ").find((x) => x.nazwa === param);
    return [wstecz("#/pewniaczki", "Pewniaczki"), el("h1", {}, param),
      el("p", { class: "podtytul" }, s ? `${s.procent}% arkuszy · zadań: ${s.zadania.length}` : "Brak takich zadań w tym zakresie."),
      await listaZadan(s ? s.zadania : [])];
  }
  if (strona === "sprawdziany") return stronaSprawdzianow();
  if (strona === "sprawdzian") {
    const s = sprawdziany.find((x) => x.id === param);
    if (!s) return [el("p", { class: "pusto" }, "Nie ma takiego sprawdzianu.")];
    return [wstecz("#/sprawdziany", "Sprawdziany"), el("h1", {}, s.nazwa), await listaZadan(s.zadania.map((z) => ({ a: s, z })), false)];
  }
  if (strona === "generator") return stronaGeneratora();
  if (strona === "teoria" && TEORIA[param]) return stronaTeorii(param);
  if (strona === "synchro") return stronaSynchro();
  return stronaArkuszy(lista);
}

let numerRysowania = 0;
async function rysuj(zPrzejsciem) {
  const numer = ++numerRysowania;
  const [, strona = "arkusze", param] = location.hash.split("/").map(decodeURIComponent);
  const zakladka = { arkusz: "arkusze", dzial: "dzialy", typ: "pewniaczki", sprawdzian: "sprawdziany", teoria: "dzialy" }[strona] || strona;
  for (const a of document.querySelectorAll(".menu a")) a.toggleAttribute("aria-current", false);
  document.querySelector(`.menu a[data-strona="${zakladka}"]`)?.setAttribute("aria-current", "page");

  const dzieci = await zbuduj(strona, param);
  if (numer !== numerRysowania) return; // użytkownik kliknął już gdzie indziej

  const podmien = () => {
    widok.replaceChildren(...dzieci);
    scrollTo({ top: 0, behavior: "instant" });
  };
  // przejście fotografuje całą stronę: na telefonie pomijamy
  if (zPrzejsciem && document.startViewTransition && !bezRuchu.matches && !document.hidden && matchMedia("(min-width: 900px)").matches) {
    await document.startViewTransition(podmien).updateCallbackDone;
  } else {
    podmien();
  }
  odswiezPostep();
  blisko.disconnect();
  const karty = widok.querySelectorAll(".zadanie");
  if (karty.length) for (const k of karty) blisko.observe(k);
  else sklad(widok);
}

const odswiez = (zPrzejsciem = false) => rysuj(zPrzejsciem).catch((e) => { widok.textContent = `Błąd wczytywania: ${e.message}`; });

wyborFiltra.value = czytaj("filtr", "2015");
ukryjUmiem.checked = czytaj("ukryj", false);
wyborFiltra.addEventListener("change", () => { zapisz("filtr", wyborFiltra.value); odswiez(); });
ukryjUmiem.addEventListener("change", () => { zapisz("ukryj", ukryjUmiem.checked); odswiez(); });
document.getElementById("motyw").addEventListener("click", () => {
  const root = document.documentElement;
  const ciemny = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = ciemny ? "light" : "dark";
  zapisz("motyw", root.dataset.theme);
});
window.addEventListener("hashchange", () => odswiez(true));

if (DANE.index) {
  arkusze = DANE.index;
  odswiez().then(() => synchroTeraz(true));
  document.addEventListener("visibilitychange", () => { if (!document.hidden) synchroTeraz(true); });
} else {
  widok.textContent = "Błąd wczytywania: brak pliku data/index.js.";
}
