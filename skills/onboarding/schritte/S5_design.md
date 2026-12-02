# S5 · Design (zweistufig: erst Wireframe, dann Gestaltung)

Ziel: Der Nutzer hat erst einen Aufbau (Wireframe) und dann einen von drei Entwürfen gewählt. Erst danach werden Schriften nach `fonts/` gelegt und die Regeln in `basis/design.json` festgeschrieben. Es gibt **kein festes Grunddesign**. Grundlage sind `vorlagen/design-regeln.md` und `vorlagen/wireframes.md`.

## A. Referenz analysieren
1. Alle Design-Quellen aus dem Inventar lesen: den bisherigen Lebenslauf, bisherige Anschreiben und alles in `basis/unterlagen/design-referenz/`. Für jede festhalten (Notiz `arbeit/_design/referenz-analyse.md`):
   - Schriften: bei PDF mit `pdffonts` auslesen, bei Bildern den Charakter beschreiben (Serif/Sans, geometrisch/humanistisch, Strichstärke). Ist die Schrift nicht frei (z. B. Calibri, Helvetica, Avenir), die freie Entsprechung aus `vorlagen/design-regeln.md` notieren.
   - Farben: Akzent- und Textfarben als Hex (bei PDF aus der Datei, bei Bildern per Farbmessung).
   - Aufbau: Spalten, Kopf (voll/kompakt), Foto, Reihenfolge der Abschnitte, Datumsposition, Überschriftenstil, Linien, Weißraum.
   - Was davon ATS-kritisch ist und umgebaut werden muss (z. B. Seitenleiste, Icons, Skill-Balken).
   Dem Nutzer in 3–4 Zeilen zeigen, was erkannt wurde. Gibt es keine Design-Quelle: notieren und Entwurf A aus Zielrollen und Branchen ableiten. → `referenz_analysiert`

## B. Aktuelle Konventionen (optional)
2. Frage: „Soll ich kurz recherchieren, was für deine Zielrollen und Branchen aktuell üblich ist (z. B. Reihenfolge Kompetenzen/Berufserfahrung, Foto, Länge)?“ (Ja (Empfehlung) · Nein). Bei Ja: 2–4 Websuchen, Ergebnis als 3–5 Stichpunkte mit Quellen in `referenz-analyse.md` und als Empfehlung für Schritt C. Bei Nein: `kriterium S5 trends_recherchiert uebersprungen`. → `trends_recherchiert`

## C. Wireframe wählen (Aufbau, noch ohne Gestaltung)
3. Die Wireframes W1–W3 aus `vorlagen/wireframes.md` als graue Blockskizzen rendern (Lebenslauf Seite 1 und Anschreiben, nebeneinander, PNG) und senden. Danach Frage für Frage:
   1. Wireframe: W1 · W2 · W3 (Empfehlung nach Referenz und Recherche zuerst)
   2. Kopf je Ausgabe: für Portal-Uploads und Online-Formulare · für E-Mail- und Druck-Bewerbungen (Optionen je: voll · kompakt · minimal, Erklärung siehe `wireframes.md`)
   3. Reihenfolge im Lebenslauf: Kompetenzen vor Berufserfahrung · Berufserfahrung vor Kompetenzen (mit der Empfehlung aus B und einem Satz Begründung)
   4. Profil-Abschnitt (3 Sätze oben im Lebenslauf): ja · nein. Foto: ja (Position laut Wireframe) · nein
   Die Antworten in `arbeit/_design/wireframe.json` speichern. → `wireframe_gewaehlt`

## D. Drei Entwürfe
4. Auf dem gewählten Wireframe drei Entwürfe bauen, nach den Regeln in `vorlagen/design-regeln.md`:
   - **A „Aus deinen Unterlagen“:** Charakter der Referenz (Farbwelt, Schriftklasse, Gewichtung), ATS-gerecht einspaltig. Schrift: die Originalschrift, wenn sie frei ist, sonst die freie Entsprechung.
   - **B und C „Alternativen“:** bewusst anders. Jede unterscheidet sich von A in mindestens 3 von 4 Merkmalen (Schriftklasse/-familie · Akzentfarbton · Überschriftenstil · Kopfanordnung im Rahmen des Wireframes), und B und C unterscheiden sich auch voneinander. Die Schriften für B und C kommen aus dem Schriftenpool in `design-regeln.md` und dürfen nicht die von A sein.
   Für die Vorschau werden die Schriften **in die Arbeitsumgebung** geladen (`python3 werkzeuge/schrift_laden.py arbeit/_design/vorschau-fonts "<Familie>" 400 600 700`), **nicht** nach `fonts/`.
   Je Entwurf Seite 1 des Lebenslaufs mit echten Kopfdaten, Profil und Kompetenzen des Nutzers sowie Kopf und erstem Absatz eines Anschreibens (Platzhaltertext erlaubt, als Muster markiert) als PNG rendern. → `entwuerfe_erstellt`
5. Die drei Vorschauen zu einem Vergleichsbild nebeneinander (A · B · C) zusammensetzen und senden. Zu jedem Entwurf eine Zeile: Schriften, Akzentfarbe, Charakter, wozu er passt. → `vergleich_gezeigt`
6. Auswahl: A · B · C · Mischung (z. B. „B mit der Farbe von A“). Bei Änderungswünschen eine neue Vorschau, höchstens 3 Runden. Erst nach der Zustimmung: → `design_gewaehlt`

## E. Festschreiben (erst jetzt)
7. Nur die Schriften des gewählten Entwurfs in den Ordner laden: `python3 werkzeuge/schrift_laden.py fonts "<Familie>" <Gewichte>` (je Schriftrolle), Lizenzdateien liegen mit in `fonts/`. Kontrolle: jede in `design.json` genannte Datei existiert, keine variablen Fonts. → `schriften_abgelegt`
8. `basis/design.json` nach dem Schema in `vorlagen/design-regeln.md` speichern: Wireframe, Kopfvarianten, Reihenfolge, Schriften, Farben, Größen, Abstände, Herkunft (welcher Entwurf, welche Referenz) und unter `anpassungen` jeden kleinen Wunsch mit Datum. Den Vorschau-Ordner `arbeit/_design/vorschau-fonts/` nicht in den Ordner zurückschreiben. JSON prüfen. → `design_gespeichert`

Ende: `abschliessen S5`, direkt weiter mit S6.
