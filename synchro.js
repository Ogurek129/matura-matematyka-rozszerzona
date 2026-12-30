// Synchronizacja ocen przez prywatny gist na GitHubie. Token zostaje tylko w tej przeglądarce.
// Każdy wpis ma czas zmiany t; przy łączeniu wygrywa nowszy.
const PLIK_GISTA = "matura-postep.json";

function scal(zdalny, lokalny) {
  const wynik = { ...zdalny };
  for (const [k, v] of Object.entries(lokalny)) {
    if (!wynik[k] || (v.t || 0) >= (wynik[k].t || 0)) wynik[k] = v;
  }
  return wynik;
}

async function synchronizuj(token, lokalny, pobierz = fetch) {
  const api = async (sciezka, opcje = {}) => {
    const r = await pobierz(`https://api.github.com${sciezka}`, {
      cache: "no-store",
      ...opcje,
      headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github+json" },
    });
    if (!r.ok) throw new Error(r.status === 401 || r.status === 403 || r.status === 404 ? `GitHub odrzucił token (${r.status}). Sprawdź uprawnienie Gists.` : `GitHub odpowiedział ${r.status}`);
    return r.json();
  };
  const znaleziony = (await api("/gists?per_page=100")).find((g) => g.files[PLIK_GISTA]);
  let zdalny = {};
  if (znaleziony) {
    const plik = (await api(`/gists/${znaleziony.id}`)).files[PLIK_GISTA];
    try { zdalny = JSON.parse(plik.content); } catch { throw new Error("Plik z postępem na GitHubie jest uszkodzony, nic nie nadpisuję."); }
  }
  const razem = scal(zdalny, lokalny);
  const tresc = JSON.stringify(razem);
  if (!znaleziony || tresc !== JSON.stringify(zdalny)) {
    const body = JSON.stringify({ description: "Postęp: matura z matematyki", public: false, files: { [PLIK_GISTA]: { content: tresc } } });
    await api(znaleziony ? `/gists/${znaleziony.id}` : "/gists", { method: znaleziony ? "PATCH" : "POST", body });
  }
  return razem;
}

if (typeof module !== "undefined") module.exports = { scal, synchronizuj, PLIK_GISTA };
