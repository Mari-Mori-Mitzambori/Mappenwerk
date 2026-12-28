---
name: mappe-bauen
description: Setzt Anschreiben und Lebenslauf im gewählten Design ATS-lesbar als PDF und hängt die Anlagen an. Ergebnis ist eine fertige Bewerbungsmappe.
---

# Mappe bauen

Voraussetzung: Onboarding abgeschlossen (`config/status.json`); Ausnahmen sind S5 (Vorschauen, mit Vorschau-Schriften) und S8/S9 (Probe-Mappe).

Eingang: `arbeit/<stelle>/anschreiben.html`, `lebenslauf.html` und `pruefung.md` (Kopfvariante). Ausgang: `fertig/YYYY-MM-DD_Firma_Rolle.pdf` (Probelauf: Präfix `PROBE_`).

## Design
Verbindlich ist `basis/design.json` (Wireframe, Kopfvarianten, Reihenfolge, Schriften, Farben, Größen, Ränder, Überschriften, Kopfstil mit Farbband, Dichte, Foto, Anpassungen). Die Richtung (`richtung`) erklärt die Absicht hinter dem Design; bei Zweifelsfällen im Layout gilt die Leitidee. Details zu Wireframes in `vorlagen/wireframes.md`, feste Regeln in `vorlagen/design-regeln.md`. Dazu gilt immer:
- Schriften nur aus `fonts/` im Ordner, genau die Dateien aus `design.json`, per `@font-face` mit fester `font-weight`. Keine Systemschriften, keine variablen Fonts.
- Kopf in Anschreiben und Lebenslauf in der Variante aus `pruefung.md` (`portal` oder `email_druck`), in beiden Dokumenten gleich.
- Anschreiben: genau 1 Seite, ohne Foto. Bei Kopf „voll“ oder „kompakt“: Datum „[Ort], TT.MM.JJJJ“ laut Wireframe. Bei „minimal“: kein Briefkopf und kein Empfängerblock, Kontakt unter dem Namen. Betreff ohne das Wort „Betreff“; kein Fett, keine Aufzählungen im Fließtext; Grußformel ohne Komma, Name darunter.
- Lebenslauf: höchstens 2 Seiten, einspaltig, Abschnitte in der Reihenfolge aus `design.json`; Foto laut `design.json` (fehlt die Datei: ohne Foto); Folgeseiten-Kopfzeile laut `design.json`.
- Abstände: Stehen in `design.json` unter `abstaende_pt` Werte (z. B. `ueberschrift_oben`, `ueberschrift_unten`, `station`, `stichpunkt`), gelten sie. Lieber Luft als Dichte: Wirkt eine Seite gestaucht, zuerst Abstände prüfen, dann den Seitenumbruch.
- Stationen nie über den Seitenumbruch trennen (`page-break-inside: avoid`); bleibt Seite 1 dadurch unten frei, ist das in Ordnung.
- Geschützte Leerzeichen zwischen Zahl und Einheit („1.500&nbsp;€“, „40&nbsp;%“, „3&nbsp;Mio.“), damit nichts getrennt wird.
- ATS: Kontaktdaten im Seiteninhalt (nicht in `@page`-Rändern), echte Textebene, Lesereihenfolge im HTML gleich der sichtbaren Reihenfolge, übliche Abschnittsnamen. Im Kopf stehen Name und Kontakt im normalen Textfluss an erster Stelle, nie absolut platziert: Sonst können sie beim Auslesen ans Seitenende rutschen.

## Ablauf
1. In der Arbeitsumgebung prüfen, ob `weasyprint`, `pypdf` und `fonttools` vorhanden sind, sonst installieren (`pip install weasyprint pypdf fonttools --break-system-packages`). Die Schriften aus `fonts/` im Ordner holen. Fehlt eine Datei aus `design.json`: `python3 werkzeuge/schrift_laden.py --design basis/design.json fonts` ausführen und die neuen Dateien in `fonts/` im Ordner ablegen. Nie auf eine andere Schrift ausweichen, ohne den Nutzer zu fragen.
2. Beide HTML-Dateien mit dem Design zu PDF rendern, immer `write_pdf(..., hinting=True)`. Stehen `@font-face`-Regeln in einem eigenen Stylesheet, dieselbe `FontConfiguration` an `CSS(...)` und `write_pdf(...)` übergeben und **`CSS(..., base_url=<Projektordner>)` setzen**, sonst werden relative Schriftpfade nicht gefunden und weasyprint weicht still auf eine Systemschrift aus. Im `@font-face` als `font-family` den echten Familiennamen aus `design.json` verwenden, damit `pdffonts` ihn zeigt.
3. Prüfen: Anschreiben genau 1 Seite, Lebenslauf höchstens 2 Seiten. Passt es nicht, Text kürzen (nie Schrift unter 10 pt, nie Ränder unter die Werte aus `design.json`). Nach dem Kürzen die Ähnlichkeitsprüfung erneut laufen lassen.
4. Mit `pypdf` zusammenführen: Anschreiben · Lebenslauf · Anhänge in der Reihenfolge aus `basis/profil.md`, unverändert. Optionale Anhänge nur, wenn der Nutzer für diese Stelle zugestimmt hat, am dort genannten Platz. Keine weiteren Dateien. Fehlt ein Anhang oder ist er keine PDF: nicht raten, in der Zusammenfassung melden und die Mappe ohne ihn bauen.
5. Kontrolle:
   - Seite 1 und 2 als Bild rendern und ansehen; keine leeren Seiten, Links klickbar.
   - `pdffonts`: nur die Familien aus `design.json`, alle eingebettet. Taucht eine andere Schrift auf (z. B. DejaVu, Inter, Liberation), wurde ausgewichen: Pfade und `base_url` prüfen und neu rendern.
   - **ATS-Textprobe:** `pdftotext` auf Anschreiben und Lebenslauf: Name, E-Mail und Telefon sind enthalten, der Name steht am Anfang, Abschnittsnamen stehen in der richtigen Reihenfolge und werden nicht als einzelne Buchstaben ausgelesen („P R O F I L“; mit `pdftotext` und `pypdf` prüfen; dann die Sperrung verringern, 0,5 pt ist im Test unauffällig), keine Silbensalate oder vertauschten Spalten.
6. Speichern als `fertig/YYYY-MM-DD_Firma_Rolle.pdf` (Firma und Rolle kurz, ohne Leer- und Sonderzeichen; gibt es die Datei schon, `_2` anhängen) im Ordner und in den Chat senden. Danach im Verlauf den Status `mappe` bzw. `mappe (manuell)` setzen.
