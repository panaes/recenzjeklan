# Magazyn Klan – baza tekstów

Przeszukiwalne archiwum pełnych tekstów magazynu hip-hopowego **Klan** (1997): wywiady, artykuły, relacje, recenzje płyt, ze skanami stron.

Zawartość: nr 1 (VII–VIII 1997), nr 2 (IX–X 1997), nr 3/4 (1998, w trakcie korekty).

## Struktura
- `index.html` – strona (wyszukiwarka, spis treści, czytnik, skany)
- `data.json` – teksty i metadane
- `img/` – skany stron (`k01_pNN.jpg`, `k02_pNN.jpg`, `k03_pNN.jpg`)

## Uruchomienie lokalnie
Strona wczytuje `data.json`, więc nie zadziała z dwukliku (file://). W folderze uruchom:

    python -m http.server

i otwórz http://localhost:8000

## GitHub Pages
Settings → Pages → Source: branch `main`, folder `/ (root)`.

Teksty i skany pozostają własnością wydawcy (Wydawnictwo RRX) i autorów.
