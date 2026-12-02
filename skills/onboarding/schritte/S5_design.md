# S5 · Design (aus einer Recherche zum Zielmarkt)

Ziel: Der Nutzer wählt aus drei **individuellen, klar verschiedenen** Entwürfen. Jeder Entwurf ist aus einer Recherche hergeleitet: Was ist im Zielmarkt der Person (Land, Branche, Rolle, Level) bei Lebenslauf und Anschreiben üblich, angebracht und gerade zeitgemäß? Dazu kommt, was die Person ausmacht. Es gibt **kein festes Grunddesign und keine Standardentwürfe**. Erst nach der Wahl werden Schriften nach `fonts/` gelegt und die Regeln in `basis/design.json` festgeschrieben. Feste Regeln (ATS, Lesbarkeit) stehen in `vorlagen/design-regeln.md`, die Grundgerüste in `vorlagen/wireframes.md`.

Alle Notizen dieses Schritts liegen in `arbeit/_design/`.

## A. Ausgangslage (automatisch, keine Rückfragen)
1. Aus `basis/profil.md` und `basis/wissenspool.md` festhalten (`arbeit/_design/ausgangslage.md`):
   - Zielrollen (Priorität 1 und 2), Level, Branchen stark und mittel, Region und Land, Sprache der Bewerbungen, typische Unternehmensarten und -größen, wahrscheinliche Bewerbungswege (Portal, E-Mail)
   - 3–5 Persönlichkeitsmerkmale aus dem Pool (z. B. „strukturiert“, „kreativ“, „ruhig unter Druck“), mit Beleg
   - die Stärke des Profils in einem Satz (z. B. „bekannte Arbeitgeber“, „breites Toolset“, „Quereinstieg mit starkem Projekt“)
2. Design-Quellen aus dem Inventar lesen, falls vorhanden (bisheriger Lebenslauf, bisherige Anschreiben, `basis/unterlagen/design-referenz/`). Für jede notieren: Schriften (bei PDF mit `pdffonts`, sonst Charakter beschreiben; nicht freie Schriften mit freier Entsprechung aus `design-regeln.md`), Farben als Hex, Aufbau, was davon ATS-kritisch ist. Eine Vorlage ist **ein Baustein**, kein Ausgangspunkt, den die Entwürfe nur abwandeln.
   → `ausgangslage_erfasst`

## B. Marktrecherche (Pflicht)
3. Mit der Websuche recherchieren, **mindestens 6 Suchen**, verteilt auf diese Fragen (immer mit Land, Branche und Rolle der Person, bei Trends mit dem aktuellen Jahr):
   1. **Konventionen im Zielland:** Foto ja/nein, Länge, persönliche Angaben, Form des Anschreibens (z. B. DIN 5008 in Deutschland), Datumsformat.
   2. **Erwartungen in Branche und Rolle:** Wie zurückhaltend oder gestalterisch dürfen Unterlagen sein? (z. B. Recht, Finanzen, öffentlicher Dienst eher zurückhaltend; Marketing, Design, Medien, Startups mehr Spielraum; Technik eher dicht und sachlich.) Was signalisiert Kompetenz in diesem Feld?
   3. **Aktuelle Gestaltungstrends** für Bewerbungsunterlagen und was davon ATS-tauglich ist.
   4. **Erscheinungsbild typischer Zielarbeitgeber:** 2–4 typische Arbeitgeber aus den Zielbranchen (Karriereseiten, Arbeitgebermarke): Farbwelt, Typografie, Tonalität. Das ist ein Signal dafür, was in diesem Markt als passend wirkt. Markenzeichen und Logos werden nie übernommen.
   5. **Level:** Was erwarten Recruiter bei diesem Level an Dichte, Länge und Gewichtung (z. B. Berufseinstieg vs. Führung)?
   Quellen: bevorzugt Karriereservices von Hochschulen, Arbeitsagentur, Personalberatungen und Recruiter, Branchenmedien. Reine Vorlagen-Shops nie als einzige Quelle für einen Befund. Auf das Datum achten.
4. Ergebnis als `arbeit/_design/markt-recherche.md`:
   - **Befunde**, je mit Quelle und Datum, sortiert nach: Konvention (fast verbindlich) · Erwartung (was gut ankommt) · Trend (aktuell, optional) · Tabu (was schadet)
   - **Gestaltungsspielraum** auf einer Skala von 1 (sehr zurückhaltend) bis 5 (deutlich gestalterisch), mit zwei Sätzen Begründung
   - **Empfehlungen** für den Aufbau: Foto, Reihenfolge Kompetenzen/Berufserfahrung, Profil-Abschnitt, Länge
   Dem Nutzer die 4–6 wichtigsten Befunde in einfachen Worten zeigen (je eine Zeile) und den Spielraum nennen. Die Quellen als Liste darunter. → `markt_recherchiert`

## C. Aufbau klären (Frage für Frage)
5. Die Inhalts-Entscheidungen vor der Gestaltung, jeweils mit der Empfehlung aus der Recherche zuerst und einem Satz Begründung:
   1. Foto: ja · nein
   2. Reihenfolge im Lebenslauf: Kompetenzen vor Berufserfahrung · Berufserfahrung vor Kompetenzen
   3. Profil-Abschnitt (3 Sätze oben im Lebenslauf): ja · nein
   4. Kopf je Ausgabe: für Portal-Uploads und Online-Formulare · für E-Mail- und Druck-Bewerbungen (Optionen je: voll · kompakt · minimal, Erklärung siehe `wireframes.md`)
   Die Antworten in `arbeit/_design/aufbau.json` speichern. Das Grundgerüst (W1–W3) wählt der Nutzer nicht vorab. Es gehört zur jeweiligen Designrichtung und wird mit ihr gewählt. → `aufbau_gewaehlt`

## D. Drei Designrichtungen ableiten
6. Aus Recherche und Person **drei Richtungen** entwickeln. Alle liegen im Spielraum aus B: eine am zurückhaltenden Rand, eine in der Mitte, eine am mutigen Rand. Jede Richtung bekommt in `arbeit/_design/richtungen.md`:
   - einen **eigenen Namen**, der die Idee trägt (z. B. „Klare Kante“, „Redaktionell“, „Leise Präzision“), keine Allerweltsnamen wie „Modern“ oder „Klassisch“
   - eine **Leitidee** in einem Satz: warum gerade diese Optik für diese Person in diesem Markt
   - **Herleitung:** mindestens zwei Befunde aus B und mindestens ein Persönlichkeitsmerkmal aus A, auf die sie sich stützt
   - **Typografie:** Schriftpaar (Text + Überschrift) frei aus Google Fonts gewählt, passend zum Charakter der Richtung, mit einem Satz Begründung (Regeln in `design-regeln.md`, Abschnitt „Schriftwahl“)
   - **Farbwelt:** Akzent- und Sekundärfarbe als Hex mit Herleitung (Branche, Zielarbeitgeber, Persönlichkeit), Farbmenge (neutral · akzentuiert · farbig)
   - **Gestaltungsdetails:** Grundgerüst W1–W3, Kopfanordnung, Überschriftenstil, Trenner (Linie, Weißraum, Farbfläche ohne Text), Datumsdarstellung, Dichte und Rhythmus
   Gibt es eine Design-Vorlage des Nutzers, darf **eine** der drei Richtungen ihre Weiterentwicklung sein, wenn die Recherche sie stützt. Steht die Vorlage im Widerspruch zu Befunden, wird das als Hinweis gezeigt, nicht still übernommen.
7. **Vielfaltsprüfung** (Pflicht, in `richtungen.md` als Tabelle festhalten): die drei Richtungen in diesen 7 Merkmalen gegenüberstellen: Schriftklasse Text · Schriftklasse Überschrift · Akzentfarbton · Farbmenge · Überschriftenstil · Kopfanordnung · Dichte/Rhythmus. Jedes Paar muss sich in **mindestens 5 von 7** unterscheiden. Dazu gilt:
   - keine zwei Richtungen mit demselben Schriftpaar oder mit Akzentfarben unter 60° Farbtonabstand (oder beide neutral)
   - keine Richtung, die nur der übliche Standard ist (z. B. serifenlose Schrift, Blau, linksbündig, dünne Linie), außer die Recherche verlangt genau das ausdrücklich. Dann wird es in der Herleitung begründet.
   - Gewohnheitsschriften (siehe `design-regeln.md`) nur mit Begründung aus der Recherche
   Besteht eine Richtung die Prüfung nicht, wird sie überarbeitet, bevor etwas gerendert wird. → `richtungen_abgeleitet`

## E. Entwürfe und Vergleich
8. Je Richtung einen Entwurf bauen, nach den festen Regeln in `vorlagen/design-regeln.md` und dem Aufbau aus C. Für die Vorschau werden die Schriften **in die Arbeitsumgebung** geladen (`python3 werkzeuge/schrift_laden.py arbeit/_design/vorschau-fonts "<Familie>" 400 600 700`), **nicht** nach `fonts/`. Ist eine Schrift nicht ladbar, eine andere mit demselben Charakter wählen und die Vielfaltsprüfung erneut ansehen.
   Je Entwurf als PNG rendern: Seite 1 des Lebenslaufs mit echten Kopfdaten, Profil, Kompetenzen und der ersten Station des Nutzers sowie das Anschreiben mit Kopf und erstem Absatz (Platzhaltertext erlaubt, als Muster markiert). → `entwuerfe_erstellt`
9. Die drei Vorschauen zu einem Vergleichsbild nebeneinander zusammensetzen und senden. Zu jedem Entwurf drei Zeilen: Name und Leitidee · „Warum für dich“ (Befund + Merkmal) · Schriften, Farben, Grundgerüst. → `vergleich_gezeigt`
10. Auswahl: Entwurf 1 · 2 · 3 · Mischung (z. B. „2 mit der Farbe von 1“) · Keiner passt. Bei Änderungswünschen eine neue Vorschau. Bei „Keiner passt“: kurz fragen, was stört (zu zurückhaltend · zu auffällig · Schrift · Farbe · Aufbau), die Antwort in `richtungen.md` festhalten, den Spielraum anpassen und drei neue Richtungen nach D entwickeln. Höchstens 3 Runden; danach den nächstbesten Entwurf als Ausgangspunkt vorschlagen. Erst nach ausdrücklicher Zustimmung: → `design_gewaehlt`

## F. Festschreiben (erst jetzt)
11. Nur die Schriften des gewählten Entwurfs in den Ordner laden: `python3 werkzeuge/schrift_laden.py fonts "<Familie>" <Gewichte>` (je Schriftrolle), Lizenzdateien liegen mit in `fonts/`. Kontrolle: jede in `design.json` genannte Datei existiert, keine variablen Fonts. → `schriften_abgelegt`
12. `basis/design.json` nach dem Schema in `vorlagen/design-regeln.md` speichern: Richtung (Name, Leitidee, Herleitung, Verweis auf `arbeit/_design/markt-recherche.md`), Grundgerüst, Kopfvarianten, Reihenfolge, Schriften, Farben, Größen, Abstände und unter `anpassungen` jeden kleinen Wunsch mit Datum. Den Vorschau-Ordner `arbeit/_design/vorschau-fonts/` nicht in den Ordner zurückschreiben. JSON prüfen. → `design_gespeichert`

Wiederaufnahme nach Abbruch: vorhandene Dateien in `arbeit/_design/` weiterverwenden; die Recherche nur wiederholen, wenn sich Zielprofil oder Branchen geändert haben.
Ende: `abschliessen S5`, direkt weiter mit S6.
