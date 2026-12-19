# Prajzské kilo – Závod na hranicích dějin

Příběhový web závodu Prajzské kilo 2027 (Běžecký klub Ludgeřovice, z. s.).
Běží na https://prajzskekilo.bkludgerovice.cz/ (GitHub Pages z větve `main`).
Oficiální web s přihláškou: https://www.bkludgerovice.cz/prajzske-kilo/

## Co je kde
- `index.html`, `img/` – hotový web (generovaný, ručně neupravovat).
- `zdroj/texts.py` – všechny texty v češtině, polštině a angličtině.
- `zdroj/template.html` – vzhled a logika stránky.
- `zdroj/mapa/` – mapa trasy (`mapgen.py` kreslí SVG).

Úprava textů: změnit `zdroj/texts.py`, pak vygenerovat znovu (`build.py` a `build_static.py`).

Podobizny: Česká digitální knihovna (volné dílo). Mapy a tisky 1742: Biblioteka Narodowa (Polona), volné dílo.
