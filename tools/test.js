// node tools/test.js — sprawdza statystyki, filtr i spójność danych w data/
const assert = require("assert");
const fs = require("fs");
const path = require("path");
const { filtruj, statystyki, przelacz, ocena, waga } = require("../logika.js");

const niewiem = przelacz({ zrobione: true, umiem: true }, "nie");
assert.deepStrictEqual([niewiem.zrobione, niewiem.umiem, ocena(niewiem)], [true, false, "nie"]);
assert.strictEqual(ocena(przelacz(niewiem, "nie")), "");
assert(waga(niewiem) < waga({ pomoc: true }) && waga({ pomoc: true }) < waga(undefined) && waga(undefined) < waga({ umiem: true }));

const z = (nr, dzial, typ) => ({ nr, dzial, typ });
const probka = [
  { id: "a", formula: "2023", zadania: [z("1", "Ciągi", "t1"), z("2", "Ciągi", "t1")] },
  { id: "b", formula: "2015", zadania: [z("1", "Funkcje", "t2")] },
  { id: "c", formula: "2005", zadania: [] }, // tylko PDF: nie zaniża procentów
];
assert.deepStrictEqual(filtruj(probka, "2023").map((a) => a.id), ["a"]);
assert.deepStrictEqual(filtruj(probka, "2015").map((a) => a.id), ["a", "b"]);
assert.strictEqual(filtruj(probka, "all").length, 3);
const zPunktami = [{ id: "p", formula: "2023", zadania: [{ ...z("1", "Ciągi", "t"), pkt: 3 }, { ...z("2", "Funkcje", "u"), pkt: 1 }] }];
assert.deepStrictEqual(statystyki(zPunktami, "dzial").map((s) => s.udzial).sort(), [25, 75]);
assert.deepStrictEqual(statystyki(probka, "dzial").map((s) => [s.nazwa, s.procent, s.zadania.length]), [["Ciągi", 50, 2], ["Funkcje", 50, 1]]);

const { SZABLONY } = require("../generator.js");
const { SPRAWDZIANY } = require("../sprawdziany.js");
const nawiasyOk = (t) => (t.match(/\\\(/g) || []).length === (t.match(/\\\)/g) || []).length && (t.match(/\\\[/g) || []).length === (t.match(/\\\]/g) || []).length;
for (const s of SZABLONY) {
  for (let i = 0; i < 500; i++) {
    const x = s.gen();
    const t = x.tresc + x.rozw;
    assert(x.spr(), `generator, ${s.typ}: zły wynik w ${x.tresc}`);
    assert(nawiasyOk(t) && !/undefined|NaN|Infinity|\+-|--|\+\+|=>/.test(t), `generator, ${s.typ}: zepsuty tekst w ${x.tresc}`);
  }
}
for (const s of SPRAWDZIANY) for (const x of s.zadania) assert(nawiasyOk(x.tresc + x.rozw), `${s.id} zad. ${x.nr}: nawiasy`);

const { TEORIA } = require("../teoria.js");
assert.strictEqual(Object.keys(TEORIA).length, 10);
for (const [d, t] of Object.entries(TEORIA)) assert(nawiasyOk(t) && !/undefined/.test(t), `teoria: ${d}`);

const { scal, synchronizuj, PLIK_GISTA } = require("../synchro.js");
assert.deepStrictEqual(scal({ a: { umiem: true, t: 5 }, b: { nie: true, t: 1 } }, { a: { umiem: false, t: 3 }, b: { nie: false, t: 9 } }), { a: { umiem: true, t: 5 }, b: { nie: false, t: 9 } });
(async () => {
  let gist = null;
  const udawany = async (url, o) => {
    const json = o.method
      ? (gist = JSON.parse(o.body).files[PLIK_GISTA].content, {})
      : url.includes("per_page") ? (gist ? [{ id: "1", files: { [PLIK_GISTA]: {} } }] : []) : { files: { [PLIK_GISTA]: { content: gist } } };
    return { ok: true, json: async () => json };
  };
  await synchronizuj("x", { a: { umiem: true, t: 1 } }, udawany); // pierwsze urządzenie tworzy gist
  const drugie = await synchronizuj("x", { b: { nie: true, t: 2 } }, udawany);
  assert.deepStrictEqual(Object.keys(drugie).sort(), ["a", "b"]);
  assert.deepStrictEqual(JSON.parse(gist), drugie);
  console.log("synchro OK");
})().catch((e) => { console.error(e); process.exit(1); });

const data = path.join(__dirname, "..", "data");
// pliki mają postać DANE["nazwa"]={...};
const czytajJs = (plik) => JSON.parse(fs.readFileSync(plik, "utf8").replace(/^DANE\[[^\]]+\]=/, "").replace(/;\s*$/, ""));
if (fs.existsSync(path.join(data, "index.js"))) {
  const index = czytajJs(path.join(data, "index.js"));
  const ids = new Set();
  for (const a of index) {
    assert(!ids.has(a.id), `powtórzone id ${a.id}`);
    ids.add(a.id);
    assert(["2023", "2015", "2005"].includes(a.formula), `${a.id}: formula`);
    assert(a.pdf.length, `${a.id}: brak PDF`);
    const nry = new Set(a.zadania.map((x) => x.nr));
    assert.strictEqual(nry.size, a.zadania.length, `${a.id}: powtórzone numery zadań`);
    for (const x of a.zadania) assert(x.dzial && x.typ, `${a.id} zad. ${x.nr}: brak działu lub typu`);
    const plik = path.join(data, `${a.id}.js`);
    const s = fs.existsSync(plik) ? czytajJs(plik) : {};
    for (const [nr, v] of Object.entries(s)) {
      assert(nry.has(nr), `${a.id}: rozwiązanie do nieznanego zadania ${nr}`);
      assert(v.tresc && v.rozw, `${a.id} zad. ${nr}: brak treści lub rozwiązania`);
      for (const pole of [v.tresc, v.rozw]) {
        assert.strictEqual((pole.match(/\\\(/g) || []).length, (pole.match(/\\\)/g) || []).length, `${a.id} zad. ${nr}: niedomknięty \\(`);
        assert.strictEqual((pole.match(/\\\[/g) || []).length, (pole.match(/\\\]/g) || []).length, `${a.id} zad. ${nr}: niedomknięty \\[`);
        assert(!/[\u0000-\u0008\u000b\u000c]|\t(?=ext|imes|frac)/.test(pole), `${a.id} zad. ${nr}: zgubiony backslash w LaTeX`);
      }
    }
    assert.strictEqual(a.rozwiazane, Object.keys(s).length, `${a.id}: licznik rozwiązanych`);
  }
  console.log(`arkuszy ${index.length}, zadań ${index.reduce((n, a) => n + a.zadania.length, 0)}, z rozwiązaniem ${index.reduce((n, a) => n + a.rozwiazane, 0)}`);
}
console.log("OK");
