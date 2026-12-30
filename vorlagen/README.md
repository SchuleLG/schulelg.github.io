# Vorlagen der Lernspiele (Bienenklasse)

Übersicht aller Bilder: `index.html` (https://schulelg.github.io/vorlagen/)

- `winterlesen/bilder/` Wortbilder im neuen Bilderbuchstil (WebP, freigestellt, 340 px)
- `winterlesen/szenen/` Hintergründe und Spielteile (see, gleis, feld, tag, lok, waggon, rad, fisch0–3, geschenk0–3, sm0–4 = Schneemann in Schritten)
- `winterlesen/zeichnen/` Zeichencode: `mal.py` = Malstil (Funktion `P` malt eine Fläche mit Volumen, Randschatten, Kontur; `eye`, `cheek`, `snowcap`, `glow` ...), `bilder.py` = Wortbilder, `teile.py` = Szenen und Teile
- `winterlesen/winter_src.html` Quelltext von Winterlesen, `build.py` baut `winter/index.html`
- `winterlesen/test/t3.py` spielt alle Übungen automatisch durch, `schau.py` macht Bilder für Tablet (t), hochkant (p), Handy (m)
- `additionsgeschichten/` Mathe: 10 Kinder, Zählbiene, Eichel, Eichhörnchen, Bus und 3 Szenen (`bilder/`), Zeichencode (`zeichnen/teile.py`), Quelltext (`additionsgeschichten_src.html`), `build.py` baut `additionsgeschichten/`, `test/spielen.py t|b|p|m` spielt alles durch
- `deutsch/` Quelltexte von „Deutsch mit Elke“, `build.py` baut `deutsch/`; `bilder/` und `pics*.py` = ältere Bilder im alten Stil
- `elke/` Elke im Original und als Weihnachts-Elke (nie neu zeichnen)

## Neues Bild im neuen Stil
1. In `winterlesen/zeichnen/bilder.py` als `D['Name']=...` auf 200 × 200 zeichnen.
2. `cd winterlesen/zeichnen && python3 grid.py` (Übersicht: /tmp/grid.png), Szenen mit `python3 teile.py`.
3. `cd .. && python3 build.py`, danach testen.

Benötigt: Python mit Playwright und Pillow, Google Chrome. Nicht die fertigen Seiten bearbeiten, sondern die `_src.html`-Dateien.

Eigene Zeichnungen. Schrift: Playwrite DE Grund von TypeTogether, SIL Open Font License.
