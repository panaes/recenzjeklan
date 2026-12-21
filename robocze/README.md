# Nr 3/4 – wersja robocza (do korekty)
- data.json: zawiera nr 3/4 z tekstami prosto z OCR (pozycje z "draft":1).
- robocze/k3/best/pNNN.txt – najlepszy OCR każdej strony PDF (1–100), txt/NNN.txt – tekst pozycji wg items3.py (lista A).
- items3.py: mapa pozycji (strony PDF, typ, tytuł, kto, autor, skan_only). Recenzje PDF 81–91 do rozbicia na pojedyncze.
- add3.py: buduje nr 3 w data.json; poprawione teksty wpisać jako FULL[indeks] w corr3.py (pozycja bez "draft").
- Do przepisania ręcznie ze skanu (kolorowy druk): PDF 30–31, 67–68, 76–77, 92–96. Strona magazynu = PDF − 2.
- Sprawdzić cenę i stopkę na PDF 5.

## Tryb pracy (ustalony z Arkiem, 21.12.2026) – oszczędny
- Teksty z dobrym OCR: automatyczne czyszczenie + poprawki oczywistych błędów, bez czytania zdanie po zdaniu.
- Recenzje PDF 81–91: rozbić na osobne pozycje (wykonawca, tytuł, wytwórnia, ocena, autor), tekst po automatycznym czyszczeniu.
- Strony z kolorowym drukiem (PDF 30–31 Alkaholiks, 67–68 Czarny islam, 76–77 Kino czarnych, 92–95 Graffiti, 96 Strona Tymona):
  NIE przepisywać od razu. Najpierw pokazać Arkowi skany tych stron (podgląd), on decyduje, które przepisać.
  Pozostałe zostają jako "tylko skan" (tytuł + opis, flaga skan).
