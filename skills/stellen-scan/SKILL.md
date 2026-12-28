---
name: stellen-scan
description: Sucht Stellen (Indeed, eingang/, Chat), sortiert Doppelte aus, bewertet gegen den Wissenspool und zeigt eine Auswahlliste. Für „Lauf starten“ oder eine geschickte Stellenanzeige.
---

# Stellen-Scan

Voraussetzung: `config/status.json` zeigt `"onboarding": "abgeschlossen"`. Sonst abbrechen und das Onboarding fortsetzen (Ausnahme: Schritt 4–5 im Probelauf S8). Zielprofil, Ausschlüsse, Branchen, Suchbegriffe, Schwellen und Konnektoren stehen in `basis/profil.md`.

## 1. Suchen
- Ist der Indeed-Konnektor verfügbar: `search_jobs` mit dem `country_code` des Profils, je Suchbegriff aus `basis/profil.md` zweimal: `location` = Wohnort und = „remote“ (nur wenn remote im Profil erlaubt ist). Weitere verbundene Jobquellen aus dem Profil genauso.
- Ohne Konnektor: nur Schritt 1b.
- 1b: alle Dateien in `eingang/` sowie Anzeigen und Links aus dem Chat. Chat-Anzeigen zuerst nach 1c sichern, dann wie Dateien aus `eingang/` behandeln. Bearbeitete Dateien nach `eingang/erledigt/` verschieben.
- Alle Treffer als Kandidatenliste `arbeit/_lauf/kandidaten.json` speichern: je Treffer `firma`, `titel`, `ort`, `link` (Bewerbungs- oder Anzeigenlink), `quelle`, `job_id` (nur zur Detailabfrage, nie als Schlüssel).

### 1c. Anzeige aus dem Chat sichern (immer, vor der Bewertung)
Jede Anzeige, die der Nutzer als Text oder Link in den Chat gibt, wird als Datei in `eingang/` gespeichert, bevor sie bewertet wird.
1. Firma, Titel und Ort aus dem Text bzw. der Seite lesen.
2. Doppelte prüfen: `python3 werkzeuge/verlauf.py log/verlauf.json pruefen "<firma>" "<titel>" "<ort>" "<link>"`. Bei BEKANNT oder AEHNLICH keine neue Datei anlegen; dem Nutzer Status und Datum der vorhandenen Bewertung nennen und fragen, ob er sie trotzdem (erneut) möchte.
3. Original-Link finden:
   - Hat der Nutzer einen Link geschickt: diesen nehmen und mit WebFetch lesen.
   - Sonst online suchen (WebSearch: Firma + Titel, ggf. Ort). Reihenfolge: Karriereseite des Unternehmens · Unternehmens-Jobportal (Personio, Softgarden, join.com …) · großes Jobportal (Indeed, StepStone, LinkedIn).
   - Einen Link nur übernehmen, wenn Firma und Titel übereinstimmen; Ort und Kernaufgaben dienen als Gegenprobe. Passt er nur teilweise (z. B. ältere Fassung, anderer Standort): als „unsicher“ markieren. Nichts gefunden: „nicht gefunden“.
4. Datei schreiben: `eingang/YYYY-MM-DD_Firma_Rolle.txt` (Firma und Rolle kurz, ohne Leer- und Sonderzeichen), UTF-8, Aufbau:
```
   Quelle: Chat (eingefügt am TT.MM.JJJJ) | Link vom Nutzer
   Link: <URL> | nicht gefunden
   Link-Prüfung: bestätigt (Firma und Titel stimmen) | unsicher: <Grund>
   Weitere Fundstellen: <URL>, <URL>
   Firma: …
   Titel: …
   Ort: …
   Ansprechperson: … (falls genannt)
   Bewerbungsweg: Portal/Formular | E-Mail | unbekannt
   ---------- Anzeigentext (wie vom Nutzer eingefügt) ----------
   <Text unverändert>
   ---------- Ergänzungen aus der Online-Fassung ----------
   <nur Abschnitte, die im eingefügten Text fehlen oder abweichen, mit Quelle; sonst „keine“>
```
   Bei einem reinen Link steht unter „Anzeigentext“ der Volltext der Seite.
5. Dem Nutzer in einer Zeile bestätigen: Dateiname und Link (oder „Link nicht gefunden“).
6. Eine vom Nutzer selbst geschickte Anzeige gilt als **gewählt**: nach der Bewertung (Schritt 4–5) direkt zu Schritt 7, ohne Auswahlliste.

## 2. Doppelte aussortieren (Pflicht, per Skript)
`python3 werkzeuge/verlauf.py log/verlauf.json filtern arbeit/_lauf/kandidaten.json arbeit/_lauf/neu.json`
- Das Skript gleicht jeden Kandidaten gegen **alle** Einträge im Verlauf ab (jeder Status: vorgeschlagen, nicht gewählt, aussortiert, beworben …) und gegen die anderen Kandidaten desselben Laufs (gleiche Stelle über mehrere Suchbegriffe oder Portale).
- Abgleich: normalisierter Link (ohne Tracking-Parameter) oder normalisiert Firma + Titel + Ort (ohne Rechtsform, ohne „(m/w/d)“, ohne Gender-Endungen, ohne „hybrid/remote“). Gleiche Firma mit zu ≥ 85 % gleichem Titel gilt als AEHNLICH und wird ebenfalls nicht vorgeschlagen.
- Weiter nur mit `neu.json`. Die Anzahl der aussortierten Doppelten in der Zusammenfassung nennen.

## 3. K.-o.-Prüfung (vor dem Detailabruf, nach Titel und Ort)
Aussortieren, wenn ein Ausschluss aus `basis/profil.md` greift (Level, Rollen, Branchen, Unternehmensarten) oder der Ort außerhalb des Radius liegt und nicht remote ist. Aussortierte sofort mit Status `aussortiert` und Grund eintragen (`verlauf.py … eintragen`), damit sie nie wieder auftauchen.

## 4. Bewerten (nur die übrigen)
Volltext abrufen (`get_job_details` bzw. Datei/Link). Muss- und Kann-Anforderungen herauslesen. Jede Anforderung gegen `basis/wissenspool.md` prüfen.

| Kriterium | Punkte |
|---|---|
| Rolle | Priorität 1 = 25 · Priorität 2 = 15 · sonst 0 |
| Muss-Anforderungen | 40 × Anteil belegt. Beleg aus Dokumenten zählt voll, nur [AS] zählt halb |
| Kann-Anforderungen | 15 × Anteil belegt (gleiche Gewichtung) |
| Standort | im Radius oder remote = 10 · sonst 0 |
| Branche | stark = 10 · mittel = 5 · sonst 0 (laut Profil) |

Sonderfälle: Nennt die Anzeige keine Kann-Anforderungen, werden die 15 Punkte mit dem Anteil der Muss-Anforderungen vergeben. Ist keine Trennung in Muss und Kann erkennbar, gelten alle Anforderungen als Muss. Punkte auf ganze Zahlen runden. Reisen, Gehalt und Arbeitsmodell werden mit dem Profil verglichen und nur als Hinweis genannt. Keine Vermutungen aus privaten Umständen des Nutzers (z. B. Familie, Alter) ableiten.

Die Punkte sind eine **Orientierung, kein Urteil**. Einstufung nach den Schwellen in `basis/profil.md` (Standard: ab 75 `empfohlen` · 60–74 `beobachten` · darunter `unter Schwelle`). Gewählt werden kann jede Stelle.

## 5. Festhalten
- Für jede bewertete Stelle: `arbeit/<datum>_<firma>_<rolle>/bewertung.md` mit Anzeigentext (Volltext), Unternehmensinfo (Größe, Konzern, Börse, kurz), Punktetabelle, Tabelle Anforderung | Beleg aus dem Pool | Lücke, Du/Sie-Kultur, Ansprechperson (falls genannt), Bewerbungslink, **Werte-Signal** (ja/nein + ein kurzer Fakt: macht das Unternehmen Menschlichkeit, Teamgefühl, Glaube an das eigene Produkt oder Mehrwert für Mensch und Umwelt erkennbar? Nur Hinweis in der Auswahlliste, keine Punkte), **Bewerbungsweg** (Portal/Formular · E-Mail · unbekannt) und Tonalität (locker · ausgewogen · sachlich) mit kurzer Begründung nach `basis/stil.md`.
- Nie erfinden, was nicht in der Anzeige steht. Fehlt der Volltext: Einstufung `beobachten`, Grund „Volltext fehlt“.

## 6. Auswahlliste zeigen (Pflicht vor jeder Mappe)
1. Die Liste nach `vorlagen/auswahl-vorlage.md` als `arbeit/auswahl_YYYY-MM-DD.md` speichern und im Chat zeigen:
   - eine Tabelle, nach Punkten sortiert: Nr · Firma · Rolle · Ort/remote · Punkte · Einstufung · stärkster Treffer · größte Lücke · Link
   - Stellen unter der Schwelle gesammelt darunter („N weitere unter der Schwelle, auf Wunsch zeige ich sie“), außer der Nutzer will sie immer sehen
   - eine Zeile: „X Doppelte und Y K.-o.-Treffer aussortiert.“
2. Alle bewerteten Stellen, auch die eingeklappten unter der Schwelle, sofort mit Status `vorgeschlagen`, Punkten und Ordner eintragen (`verlauf.py … eintragen`). So taucht keine davon in einem späteren Lauf wieder auf.
3. Fragen: „Welche Stellen soll ich bewerben? (Nummern, z. B. 1, 3, 5 – oder ‚keine‘)“. Bei bis zu 4 Stellen als Mehrfachauswahl, sonst Nummern per Freitext. Der Nutzer kann vorher Anzeigen öffnen, Fragen stellen oder sich Details zu einer Stelle zeigen lassen; das beantworten, ohne schon zu schreiben.
4. **Ohne Nutzer (geplanter Lauf):** hier aufhören. Liste speichern, als Nachricht senden und auf die Auswahl im Chat warten.

## 7. Auswahl festhalten und weitergeben
- Gewählte Stellen → Status `gewaehlt`; alle übrigen aus dieser Liste → `nicht_gewaehlt` (Grund „nicht gewählt am TT.MM.JJJJ“). Beide tauchen nie wieder auf.
- Gewählte Stelle ab der Schwelle → `bewerbung-schreiben` im Normalmodus.
- Gewählte Stelle unter der Schwelle oder mit K.-o. → `pool-pflegen` §3 (Abweichungsmodus), danach `bewerbung-schreiben`.
- Mehrere gewählte Stellen nacheinander bearbeiten (wegen der Ähnlichkeitsprüfung untereinander), danach je `mappe-bauen`.
- Ist ein Tracker-Konnektor verbunden und gewünscht: je gewählter Stelle eine Karte bzw. Zeile mit Firma, Rolle, Link, Punktzahl und Status „Mappe in Arbeit“.
