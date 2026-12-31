# Silvester-bei-Kim
# Hit-Jahrgang

Musik-Partyspiel: Lied hören, Jahr, Interpret und Titel raten, Punkte sammeln.

- `hit/`: Fertige Webversion mit QR-Code. Sie läuft unter morningshow2grow.eu/hit. Zum Veröffentlichen den Ordner in das Projekt der Webseite kopieren.
- `bau/mk.py`: Erzeugt `hit/index.html`. Stile und gemeinsame Funktionen kommen aus `claude-version/page.html`. Änderungen an der Webversion hier machen, nicht in `hit/index.html`.
- `claude-version/`: Erste Version als Claude-Artifact, ein Handy geht herum. `build.py` setzt die Lieder in `page.html` ein, `ids.py` sucht die YouTube-Links.
- `katalog/`: Skript, das weitere Lieder je Interpret bei Apple (`python3 get.py it`) und Deezer (`python3 get.py dz`) sucht.
- `tests/`: Automatische Durchläufe mit Playwright. Einmal `npm install`, dann `npm test`. Playwright muss installiert sein.

Die Schriften liegen auf der Webseite unter `/fonts/`.
