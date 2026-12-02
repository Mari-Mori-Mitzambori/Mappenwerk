# S2 · Unterlagen (Frage für Frage)

Ziel: Alle Unterlagen liegen in `basis/unterlagen/`, und jede ist mit ihrer Verwendung eingeordnet. Der Ablauf ist ein Dialog: erst das Pflichtteil, dann jede weitere Dokumentart einzeln.

## A. Pflicht
1. Kurz zeigen, was jetzt passiert, und nur die Pflicht nennen: **Lebenslauf** und **mindestens ein Nachweis** (Arbeitszeugnis oder Abschlusszeugnis; ersatzweise Schulzeugnis oder Zertifikat). Ablage: in den Chat ziehen oder nach `basis/unterlagen/` kopieren. Warten. → `pflicht_gezeigt`
2. Im Chat angehängte Dateien selbst nach `basis/unterlagen/` kopieren. Jede Datei kurz anlesen und einordnen. Lebenslauf erkannt → `lebenslauf_vorhanden`. Nachweis erkannt → `nachweis_vorhanden`. Fehlt etwas: genau benennen und warten. Diese Kriterien lassen sich nicht überspringen.
   - Ist der Lebenslauf eine gestaltete Datei (PDF/DOCX mit Layout), sie zusätzlich als **Design-Quelle** vormerken (für S5).

## B. Weitere Dokumente, einzeln abfragen
3. Frage: „Liegen dir weitere Dokumente vor?“ (Ja, ich lege sie gleich ab · Ja, frag mich die Arten einzeln ab (Empfehlung) · Nein, weiter). Bei „Nein“ direkt zu C.
4. Bei „einzeln“ nacheinander je **eine** Frage zu jeder Art, die noch nicht vorliegt:
   1. weitere Arbeitszeugnisse
   2. Empfehlungsschreiben oder Referenzen
   3. Abschluss- und Notennachweise
   4. Zertifikate und Weiterbildungen
   5. eigene Anschreiben oder andere eigene Texte (für den Schreibstil in S6)
   6. Bewerbungsfoto
   7. Projektbelege, Abschlussarbeit, Portfolio- oder Live-Links, LinkedIn-PDF
   8. Stellenanzeigen, die dich reizen (auch alte)

   Antwortoptionen je Frage: „Ja, lege ich jetzt ab“ · „Habe ich nicht“ · „Später“.
5. **Jedes neue Dokument sofort einordnen** und den Nutzer direkt an dieser Stelle entscheiden lassen, wofür es genutzt wird (Mehrfachauswahl, Vorschlag vorausgewählt):
   - **Quelle für den Wissenspool** (immer sinnvoll)
   - **Anhang der Mappe**, mit Position: „nach dem Lebenslauf an Stelle N“ (die aktuelle Anhangsliste dazu zeigen)
   - **Stilprobe** für S6 (nur eigene Texte)
   - **Design-Referenz** für S5 (gestaltete Dokumente)
   Die Entscheidung sofort im Inventar `basis/unterlagen/INVENTAR.md` festhalten (Datei · erkannt als · Belegkürzel · Verwendung · Anhang-Position).
   Sind alle Arten abgefragt: → `weitere_abgefragt`

## C. Design-Referenz
6. Frage: „Gibt es eine Vorlage, deren Optik dir gefällt? Das kann dein bisheriger Lebenslauf oder ein Anschreiben sein, ein Screenshot, eine PDF oder ein Link.“ (Mein bisheriger Lebenslauf/Anschreiben reicht · Ja, ich lege eine Vorlage ab · Nein, schlag mir etwas vor)
   - Abgelegte Vorlagen nach `basis/unterlagen/design-referenz/` (werden nie angehängt).
   - Hinweis in einem Satz: „Die Mappe wird ATS-lesbar gebaut, also einspaltig. Von der Vorlage übernehme ich Farben, Schriftcharakter und Stil, nicht die Spalten.“
   → `design_referenz_abgefragt`

## D. Inventar bestätigen
7. Das Inventar als Tabelle zeigen (Datei · erkannt als · Belegkürzel · Verwendung · Anhang-Position) und fragen: „Fehlt noch etwas, oder kann ich loslegen?“ Kommen neue Dateien: zurück zu Punkt 5. Bei „loslegen“: → `inventar_bestaetigt`

Ende: `abschliessen S2`, direkt weiter mit S3.
