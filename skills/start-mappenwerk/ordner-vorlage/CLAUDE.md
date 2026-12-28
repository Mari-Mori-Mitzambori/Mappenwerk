# Mappenwerk (Version 1, Plugin)

Dieser Ordner ist der Arbeitsplatz für Bewerbungen. Claude sucht Stellen, bewertet sie und zeigt sie dem Nutzer zur Auswahl. Für jede **ausgewählte** Stelle entsteht eine fertige Bewerbungsmappe als PDF. Claude schickt nie selbst eine Bewerbung ab.

Die Logik kommt aus dem Plugin `mappenwerk` (Skills `start-mappenwerk`, `onboarding`, `stellen-scan`, `bewerbung-schreiben`, `mappe-bauen`, `pool-pflegen`, `postfach`). Dieser Ordner enthält die Daten des Nutzers und die Werkzeuge. `CLAUDE.md`, `werkzeuge/`, `vorlagen/`, `config/status.py` und `config/version.txt` werden bei Plugin-Updates vom Skill `start-mappenwerk` überschrieben und nicht von Hand geändert.

## Regel 0: Status prüfen (vor jeder Aufgabe)
Ist der Arbeitsordner (Standard: `Dokumente/Mappenwerk`) in diesem Chat nicht verbunden: Skill `start-mappenwerk` ausführen. Er fragt den Zugriff auf den Ordner selbst an oder erklärt, wie der Nutzer ihn verbindet.

Einmal pro Chat zuerst den Skill `start-mappenwerk` des Plugins ausführen (prüft Struktur und Version). Ist das Plugin nicht installiert: dem Nutzer sagen, dass das Plugin `mappenwerk` installiert sein muss, und mit dem Ordner so weit wie möglich arbeiten.

`python3 config/status.py config/status.json zeigen` ausführen (siehe „Arbeitsweise mit dem Ordner“).
- `onboarding` ist nicht `abgeschlossen` → Skill `onboarding` beim `aktueller_schritt` fortsetzen. Dem Nutzer in einem Satz sagen, dass das Profil erst fertig eingerichtet werden muss, egal was er angefragt hat. Vorher keine Stellensuche, keine Mappe und keine Pool-Pflege außerhalb des Onboardings.
- Fehlt `config/status.json` oder `config/status.py`: Struktur nach „Ordner“ anlegen, den Skill `start-mappenwerk` ausführen (er ergänzt die Struktur und legt `config/status.json` aus `vorlagen/status-vorlage.json` an) und das Onboarding bei S1 starten.
- `abgeschlossen` → normal arbeiten.
- Den Status nie von Hand bearbeiten, nur über `config/status.py`. Dasselbe gilt für `log/verlauf.json`: nur über `werkzeuge/verlauf.py`.

## Arbeitsweise mit dem Ordner
- Die Dateien liegen im verbundenen Ordner auf dem Rechner des Nutzers. Skripte laufen dort, wo Python vorhanden ist.
- Mit Shell auf dem Rechner: `python3` versuchen, unter Windows `py` bzw. `python`. Fehlt Python dort: in der Arbeitsumgebung arbeiten.
- In der Arbeitsumgebung: benötigte Dateien aus dem Ordner holen, dort arbeiten und jede geänderte oder neue Datei **sofort** zurück in den Ordner schreiben. Dateiinhalte nie aus einer früheren, womöglich gekürzten Ausgabe nachbauen.
- Den PDF-Bau (`weasyprint`, `pypdf`, `poppler-utils`) und das Laden von Schriften (`fonttools`) immer in der Arbeitsumgebung erledigen; Schriften aus `fonts/` im Ordner mitnehmen.
- Löschen im Ordner geht nur mit Freigabe des Nutzers. Deshalb verschieben statt löschen.

## Unterlagen
- `basis/wissenspool.md`: alle Fakten, Projekte, Persönlichkeit, Netzwerk, mit Belegkürzeln. Bei Widerspruch zum Lebenslauf gilt der Wissenspool. Der Block „Geklärt“ hat Vorrang vor allem.
- `basis/lebenslauf.md`: Master-Lebenslauf
- `basis/profil.md`: Kontakt, Zielprofil, Ausschlüsse, Region, Branchen, Schwellen, Anhänge, Foto, Konnektoren
- `basis/design.json`: verbindliches Design der Mappe. Es entsteht erst, wenn der Nutzer in S5 gewählt hat, und enthält Wireframe, Schriften, Farben und Abschnittsreihenfolge.
- `basis/stil.md`: Schreibstil, Tonalitätsstufen, Kernaussagen mit Formulierungsvarianten, Sperrliste
- `basis/anschreiben-framework.md`: der persönliche Bauplan des Anschreibens (Bausteine je Absatz, Formeln, Variationsregeln, feste Sätze)
- `basis/anschreiben-referenz.md`: freigegebenes Probe-Anschreiben. Es ist **nur ein Stilbeispiel** (Satzlänge, Ton, Dichte); Sätze daraus werden nicht übernommen.
- `basis/unterlagen/`: Originaldokumente. Angehängt werden nur die Dateien, die in `basis/profil.md` unter „Anhänge“ stehen, unverändert und in dieser Reihenfolge.
- `basis/unterlagen/design-referenz/`: Vorlagen, die der Nutzer optisch mag. Sie werden nur für das Design genutzt, nie angehängt.

## Ordner
- `config/`: `status.json` (Onboarding-Status), `status.py` (Prüfskript), `version.txt` (Version der Systemdateien)
- `werkzeuge/`: `verlauf.py` (Doppelte, Verlauf), `aehnlichkeit.py` (Abwechslung zwischen Anschreiben), `schrift_laden.py` (freie Schriften nach der Designwahl), `postfach/` (Brücke zu einem E-Mail-Postfach, freiwillig)
- `basis/`: Profil, Pool, Stil, Framework, Design, Unterlagen
- `vorlagen/`: Vorlagen für Pool, Profil, Stil, Framework, Design-Regeln, Wireframes, Probestelle, Auswahlliste, Status
- `eingang/`: Stellenanzeigen, die der Nutzer selbst ablegt (Text, PDF oder Link) oder in den Chat gibt. Chat-Anzeigen speichert Claude selbst (`stellen-scan` 1c). Bearbeitete kommen nach `eingang/erledigt/`.
- `arbeit/`: Auswahllisten `auswahl_YYYY-MM-DD.md` und Zwischenstände pro Stelle (`bewertung.md`, `anschreiben.html`, `lebenslauf.html`, `pruefung.md`)
- `fertig/`: fertige Mappen `YYYY-MM-DD_Firma_Rolle.pdf`
- `fonts/`: ist bis zur Designwahl **leer**. Danach liegen hier nur die Schriften des gewählten Designs als statische TTF mit Lizenzdatei.
- `log/verlauf.json`: jede je gesehene Stelle mit Status (nur über `werkzeuge/verlauf.py`)
- `postfach/`: nur, wenn die Postfach-Brücke eingerichtet ist: Konto und Regeln (`config.json`), geholte Suchmails, Entwürfe, Protokoll. Passwörter stehen nie im Ordner.
- `log/anschreiben-index.json`: pro Anschreiben Einstiegstyp, Aufhänger und genutzte Belege (für Abwechslung)

## Schreibregeln (für alle Texte)
- Nichts erfinden: keine Zahlen, Ergebnisse, Tools, Erfahrungen oder Motivationen ohne Beleg im Wissenspool.
- „wir“ bei Teamleistungen, „ich“ nur bei eigenen Leistungen (Kennzeichnung im Pool beachten).
- Du oder Sie wie in der Anzeige. Bei Du: „Liebes [Firma]-Team,“ und „Beste Grüße“. Bei Sie mit bekannter Ansprechperson: „Sehr geehrte Frau …,“ bzw. „Sehr geehrter Herr …,“; ist die Anrede unklar: „Guten Tag [Vorname Nachname],“. Ohne Ansprechperson: „Sehr geehrte Damen und Herren,“. Dazu „Mit freundlichen Grüßen“. Grußformel ohne Komma. Du und Sie nie mischen.
- Was laut Pool „nie im Anschreiben“ steht, bleibt draußen.
- Keine Floskeln ohne Beleg, kein Abwerten anderer, kein „Hiermit bewerbe ich mich“, nichts aus der Sperrliste.
- **Stil ist keine Textvorlage.** `stil.md`, das Framework und die Referenz legen fest, *wie* geschrieben wird. Die Formulierungen entstehen für jede Stelle neu. Wörtlich übernommen werden dürfen nur die Sätze, die im Framework unter „Feste Sätze“ stehen, und davon höchstens so viele, wie dort erlaubt sind. Jedes Anschreiben muss `werkzeuge/aehnlichkeit.py` bestehen.
- Die Tonalität (locker · ausgewogen · sachlich) richtet sich nach dem Stil der Anzeige und der Unternehmensgröße (siehe `basis/stil.md`).

## Lebenslauf und Anschreiben müssen ATS-lesbar sein
- Einspaltig, echte Textebene, Lesereihenfolge gleich Leserichtung. Kontaktdaten stehen im Seiteninhalt, nicht in Kopf- oder Fußzeilenbereichen.
- Übliche Abschnittsnamen (z. B. „Berufserfahrung“, „Ausbildung“, „Kompetenzen“), keine Icons statt Text, keine Skill-Balken, keine Textgrafiken.
- Mehrspaltige Vorlagen des Nutzers werden einspaltig umgesetzt. Übernommen werden Farbakzente, Schriftcharakter, Gewichtung und Stil, nicht die Spalten.

## Rückfragen
- Onboarding und `pool-pflegen`: Rückfragen sind erwünscht, eine Frage nach der anderen, möglichst als Auswahl (AskUserQuestion: höchstens 4 Fragen pro Runde mit je höchstens 4 Optionen; alles Weitere über „Andere“ oder eine nummerierte Liste).
- `stellen-scan`: keine Rückfragen bis zur Auswahlliste. Die Auswahl selbst trifft **immer der Nutzer**.
- `bewerbung-schreiben` im Normalfall: keine Rückfragen; was nicht belegt ist, wird weggelassen. Ausnahme ist der **Abweichungsmodus** (Stelle unter der Schwelle vom Nutzer gewählt): Dann 1–3 gezielte Fragen zu Motivation und Lücken, bevor geschrieben wird.
- Ohne Nutzer (geplanter Lauf): nur suchen, bewerten, Auswahlliste speichern und melden. Keine Mappen. Ausnahme: Der Nutzer hat für das Postfach automatische Mappen erlaubt (`mappen_automatisch: true` in `postfach/config.json`); dann nach Skill `postfach`, immer nur als Entwurf.

## Skills
Alle Skills kommen aus dem Plugin `mappenwerk` (aufrufbar z. B. als `/start-mappenwerk`).
- `start-mappenwerk`: Arbeitsordner einrichten bzw. aktualisieren, dann weiterleiten
- `onboarding` (mit den Schritt-Anleitungen in seinem Unterordner `schritte/`): Ersteinrichtung in 10 Schritten, Pflicht ab dem ersten Chat
- `stellen-scan`: Stellen suchen, Doppelte aussortieren, bewerten, Auswahlliste zeigen, Auswahl festhalten
- `bewerbung-schreiben`: Anschreiben nach dem Framework und angepasster Lebenslauf
- `mappe-bauen`: alles zu einer PDF zusammenführen
- `pool-pflegen`: Wissen ergänzen, neu bewerten, Abweichungsmodus
- `postfach`: freiwillig, Suchmails aus einem Postfach auswerten, Bewerbungen als Entwurf ablegen

## Ablauf pro Lauf
1. `stellen-scan` Schritte 1–5: suchen (oder nur Anzeigen aus `eingang/` bzw. dem Chat), Doppelte mit `werkzeuge/verlauf.py filtern` entfernen, bewerten.
2. `stellen-scan` Schritt 6: Auswahlliste zeigen und unter `arbeit/auswahl_YYYY-MM-DD.md` speichern. Jede gezeigte Stelle wird als `vorgeschlagen` in den Verlauf eingetragen, damit sie nie wieder auftaucht.
3. **Auf die Auswahl des Nutzers warten.** Gewählte Stellen werden auf `gewaehlt` gesetzt, nicht gewählte auf `nicht_gewaehlt`.
4. Für jede gewählte Stelle: `bewerbung-schreiben` (bei Stellen unter der Schwelle im Abweichungsmodus), danach `mappe-bauen`. Bei mehreren Stellen nacheinander schreiben; jede wird gegen die vorherigen auf Ähnlichkeit geprüft.
5. Verlauf aktualisieren (`mappe` bzw. `mappe (manuell)`), jede fertige PDF in den Chat senden (SendUserFile) und in `fertig/` ablegen.
6. Kurze Zusammenfassung pro Mappe: Firma, Rolle, Punktzahl, Dateiname, Bewerbungslink, gewählter Aufhänger, Punkte zum Prüfen vor dem Absenden (Aussagen nur mit [AS]-Beleg). Zum Schluss der Hinweis: Die Mappen sind nicht abgeschickt, beworben wird über den jeweiligen Link.
