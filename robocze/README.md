# Nr 3/4 – wersja robocza (do korekty)
- data.json: zawiera nr 3/4 z tekstami prosto z OCR (pozycje z "draft":1).
- robocze/k3/best/pNNN.txt – najlepszy OCR każdej strony PDF (1–100), txt/NNN.txt – tekst pozycji wg items3.py (lista A).
- items3.py: mapa pozycji (strony PDF, typ, tytuł, kto, autor, skan_only). Recenzje PDF 81–91 do rozbicia na pojedyncze.
- add3.py: buduje nr 3 w data.json; poprawione teksty wpisać jako FULL[indeks] w corr3.py (pozycja bez "draft").
- Do przepisania ręcznie ze skanu (kolorowy druk): PDF 30–31, 67–68, 76–77, 92–96. Strona magazynu = PDF − 2.
- Sprawdzić cenę i stopkę na PDF 5.

## Tryb pracy dla nr 3/4 (decyzja Arka, 21.12.2026)
- Nr 3/4 robimy po staremu: pełna korekta jak przy nr 1 i 2, łącznie z przepisaniem kolorowych stron ze skanów
  (PDF 30–31, 67–68, 76–77, 92–96) i rozbiciem recenzji PDF 81–91 na pojedyncze pozycje.

## Zasada na przyszłe numery (od nr 5)
- Strony z kolorowym/nieczytelnym drukiem, których OCR nie odczyta: NIE przepisywać od razu.
  Najpierw pokazać Arkowi podgląd tych stron (obrazy), on decyduje, które przepisać; reszta zostaje jako "tylko skan".
