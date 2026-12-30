const widok = document.getElementById("widok");
const wyborFiltra = document.getElementById("filtr");
const ukryjUmiem = document.getElementById("ukryj");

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
const link = (href, tekst, klasa) => el("a", { href, class: klasa || "" }, tekst);

async function pobierzSzczegoly(id) {
  if (!szczegoly.has(id)) {
    const r = await fetch(`data/${id}.json`);
    // 404 = ten arkusz nie ma jeszcze rozwiązań
    if (!r.ok && r.status !== 404) throw new Error(`data/${id}.json: ${r.status}`);
    szczegoly.set(id, r.ok ? await r.json() : {});
  }
  return szczegoly.get(id);
}

function przycisk(k, pole, tekst) {
  const b = el("button", { type: "button", "aria-pressed": String(!!postep[k]?.[pole]) }, tekst);
  b.addEventListener("click", () => {
    const stan = { ...postep[k], [pole]: !postep[k]?.[pole] };
    postep[k] = stan;
    b.setAttribute("aria-pressed", String(stan[pole]));
    zapisz("postep", postep);
  });
  return b;
}

async function karta(a, z) {
  const s = (await pobierzSzczegoly(a.id))[z.nr] || {};
  const k = klucz(a, z);
  const tresc = el("div", { class: "tresc" });
  tresc.innerHTML = s.tresc || "<p><i>Treść zadania jest w arkuszu PDF (link niżej).</i></p>";
  let rozw;
  if (s.rozw) {
    const srodek = el("div");
    srodek.innerHTML = s.rozw;
    rozw = el("details", {}, el("summary", {}, "Pokaż rozwiązanie krok po kroku"), srodek);
  } else {
    rozw = el("p", { class: "brak" }, "Rozwiązanie jeszcze nie jest dodane.");
  }
  return el("article", { class: "zadanie" },
    el("h3", {}, `Zadanie ${z.nr}`, z.pkt ? ` (${z.pkt} pkt)` : ""),
    el("p", { class: "meta" }, link(`#/arkusz/${a.id}`, a.nazwa), ` · ${z.dzial} · ${z.typ}`),
    z.poza ? el("p", { class: "poza" }, "Poza obecnymi wymaganiami maturalnymi.") : null,
    tresc,
    el("p", { class: "pdfy" }, ...a.pdf.map((p) => el("a", { href: p.url, target: "_blank", rel: "noopener" }, p.nazwa))),
    rozw,
    el("div", { class: "postep" }, przycisk(k, "zrobione", "Zrobione"), przycisk(k, "umiem", "Umiem")),
  );
}

async function listaZadan(tytul, pary) {
  const widoczne = ukryjUmiem.checked ? pary.filter(({ a, z }) => !postep[klucz(a, z)]?.umiem) : pary;
  const karty = await Promise.all(widoczne.map(({ a, z }) => karta(a, z)));
  return [el("h2", {}, tytul), el("p", {}, `Zadań: ${widoczne.length}`), ...karty];
}

function wierszStat(s, href) {
  const umiem = s.zadania.filter(({ a, z }) => postep[klucz(a, z)]?.umiem).length;
  const zrobione = s.zadania.filter(({ a, z }) => postep[klucz(a, z)]?.zrobione).length;
  return el("li", {},
    el("a", { href, class: "wiersz" },
      el("span", { class: "nazwa" }, s.nazwa),
      el("strong", {}, `${s.procent}%`),
      el("progress", { max: "100", value: String(s.procent) }),
      el("small", {}, `w ${s.ile} z ${s.z} arkuszy · zadań ${s.zadania.length} · zrobione ${zrobione} · umiem ${umiem}`),
    ),
  );
}

function listaArkuszy(lista) {
  const lata = [...new Set(lista.map((a) => a.rok))].sort((x, y) => y - x);
  const cke = "https://cke.gov.pl/images/_EGZAMIN_MATURALNY_OD_2023/Informatory/";
  const informatory = el("p", { class: "pdfy" },
    el("a", { href: `${cke}2024/Informator_EM2024_matematyka_pr.pdf`, target: "_blank", rel: "noopener" }, "Informator CKE (rozszerzona)"),
    el("a", { href: `${cke}wybrane_wzory_matematyczne_EM2023.pdf`, target: "_blank", rel: "noopener" }, "Karta wzorów CKE"),
  );
  return [el("h2", {}, "Arkusze"), informatory, ...lata.flatMap((rok) => [
    el("h3", {}, String(rok)),
    el("ul", { class: "lista" }, ...lista.filter((a) => a.rok === rok).map((a) => {
      const zrobione = a.zadania.filter((z) => postep[klucz(a, z)]?.zrobione).length;
      return el("li", {}, el("a", { href: `#/arkusz/${a.id}`, class: "wiersz" },
        el("span", { class: "nazwa" }, a.nazwa),
        el("small", {}, a.zadania.length ? `zrobione ${zrobione} z ${a.zadania.length} · z rozwiązaniem ${a.rozwiazane}` : "tylko PDF"),
      ));
    })),
  ])];
}

const OPIS_PROCENTOW = "Procent mówi, w ilu arkuszach z wybranego zakresu było takie zadanie. To statystyka z przeszłości, nie gwarancja.";

async function rysuj() {
  const [, strona = "arkusze", param] = location.hash.split("/").map(decodeURIComponent);
  const lista = filtruj(arkusze, wyborFiltra.value);
  let dzieci;
  if (strona === "arkusz") {
    const a = arkusze.find((x) => x.id === param);
    if (!a) dzieci = [el("p", {}, "Nie ma takiego arkusza.")];
    else dzieci = [
      ...(await listaZadan(a.nazwa, a.zadania.map((z) => ({ a, z })))),
      el("p", { class: "pdfy" }, ...a.pdf.map((p) => el("a", { href: p.url, target: "_blank", rel: "noopener" }, p.nazwa))),
    ];
  } else if (strona === "dzialy") {
    dzieci = [el("h2", {}, "Działy"), el("p", {}, OPIS_PROCENTOW),
      el("ul", { class: "lista" }, ...statystyki(lista, "dzial").map((s) => wierszStat(s, `#/dzial/${encodeURIComponent(s.nazwa)}`)))];
  } else if (strona === "dzial") {
    const typy = statystyki(lista, "typ").filter((s) => s.dzial === param);
    const s = statystyki(lista, "dzial").find((x) => x.nazwa === param);
    dzieci = [el("h2", {}, `${param}: typy zadań`),
      el("ul", { class: "lista" }, ...typy.map((t) => wierszStat(t, `#/typ/${encodeURIComponent(t.nazwa)}`))),
      ...(await listaZadan(`${param}: wszystkie zadania`, s ? s.zadania : []))];
  } else if (strona === "pewniaczki") {
    dzieci = [el("h2", {}, "Pewniaczki"), el("p", {}, `Typy zadań od najczęstszego. ${OPIS_PROCENTOW}`),
      el("ul", { class: "lista" }, ...statystyki(lista, "typ").map((s) => wierszStat(s, `#/typ/${encodeURIComponent(s.nazwa)}`)))];
  } else if (strona === "typ") {
    const s = statystyki(lista, "typ").find((x) => x.nazwa === param);
    dzieci = await listaZadan(param, s ? s.zadania : []);
  } else {
    dzieci = listaArkuszy(lista);
  }
  widok.replaceChildren(...dzieci);
  window.MathJax?.typesetPromise?.([widok]);
}

const odswiez = () => rysuj().catch((e) => { widok.textContent = `Błąd wczytywania: ${e.message}`; });

wyborFiltra.value = czytaj("filtr", "2015");
ukryjUmiem.checked = czytaj("ukryj", false);
wyborFiltra.addEventListener("change", () => { zapisz("filtr", wyborFiltra.value); odswiez(); });
ukryjUmiem.addEventListener("change", () => { zapisz("ukryj", ukryjUmiem.checked); odswiez(); });
window.addEventListener("hashchange", () => { scrollTo(0, 0); odswiez(); });

fetch("data/index.json")
  .then((r) => { if (!r.ok) throw new Error(`data/index.json: ${r.status}`); return r.json(); })
  .then((d) => { arkusze = d; odswiez(); })
  .catch((e) => { widok.textContent = `Błąd wczytywania: ${e.message}`; });
