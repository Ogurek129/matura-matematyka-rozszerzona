// Czysta logika (bez DOM), żeby dało się ją sprawdzić w node: node tools/test.js
const FILTRY = {
  "2023": { nazwa: "Obecna formuła (od 2023)", formuly: ["2023"] },
  "2015": { nazwa: "Od 2015", formuly: ["2023", "2015"] },
  "all": { nazwa: "Wszystkie (od 2005)", formuly: ["2023", "2015", "2005"] },
};

function filtruj(arkusze, filtr) {
  return arkusze.filter((a) => FILTRY[filtr].formuly.includes(a.formula));
}

// Dla każdej wartości pola ("dzial" albo "typ"): w ilu % arkuszy pojawiło się choć jedno takie zadanie.
function statystyki(arkusze, pole) {
  const mapa = new Map();
  const policzone = arkusze.filter((a) => a.zadania.length);
  for (const a of policzone) {
    for (const z of a.zadania) {
      if (!z[pole]) continue;
      let s = mapa.get(z[pole]);
      if (!s) mapa.set(z[pole], (s = { nazwa: z[pole], dzial: z.dzial, arkusze: new Set(), zadania: [] }));
      s.arkusze.add(a.id);
      s.zadania.push({ a, z });
    }
  }
  const punkty = (lista) => lista.reduce((n, z) => n + (z.pkt || 0), 0);
  const wszystkie = punkty(policzone.flatMap((a) => a.zadania));
  return [...mapa.values()]
    .map((s) => ({ ...s, udzial: wszystkie ? Math.round((100 * punkty(s.zadania.map((p) => p.z))) / wszystkie) : 0, procent: Math.round((100 * s.arkusze.size) / policzone.length), ile: s.arkusze.size, z: policzone.length }))
    .sort((x, y) => y.procent - x.procent || y.zadania.length - x.zadania.length || x.nazwa.localeCompare(y.nazwa, "pl"));
}

// Oceny zadania wykluczają się nawzajem; "zrobione" jest niezależne.
const OCENY = ["umiem", "pomoc", "nie"];

function przelacz(stan, pole) {
  const nowy = { ...stan, [pole]: !stan?.[pole] };
  if (nowy[pole] && OCENY.includes(pole)) for (const inna of OCENY) if (inna !== pole) nowy[inna] = false;
  return nowy;
}

const ocena = (stan) => OCENY.find((o) => stan?.[o]) || "";
// mniejsza liczba = wyżej na liście: nie umiem, z rozwiązaniem, nieocenione, umiem
const waga = (stan) => ({ nie: 0, pomoc: 1, "": 2, umiem: 3 })[ocena(stan)];

if (typeof module !== "undefined") module.exports = { FILTRY, filtruj, statystyki, przelacz, ocena, waga };
