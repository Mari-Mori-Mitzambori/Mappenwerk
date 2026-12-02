# S2 · Unterlagen (Frage für Frage)

Ziel: Es ist geklärt, ob ein Lebenslauf vorliegt. Alle Unterlagen liegen in `basis/unterlagen/`, und jede ist mit ihrer Verwendung eingeordnet. Der Ablauf ist ein Dialog: erst die Lebenslauf-Frage, dann die Nachweise, dann jede weitere Dokumentart einzeln.

## A. Lebenslauf: vorhanden oder aufbauen?
1. Kurz sagen, was jetzt passiert (Unterlagen sammeln, daraus entsteht der Wissenspool). Dann genau eine Frage: „Hast du schon einen Lebenslauf?“
   - **Ja, ich lege ihn ab** (PDF, Word oder Text; in den Chat ziehen oder nach `basis/unterlagen/` kopieren)
   - **Ja, aber er ist veraltet oder unvollständig** (trotzdem ablegen; er wird in S3 ergänzt)
   - **Nein, noch keinen** (Claude baut ihn in S3 mit dir auf, aus deinen Dokumenten und deinen Angaben)
2. Die Antwort sofort oben in `basis/unterlagen/INVENTAR.md` festhalten, als eigene Zeile vor der Tabelle:
   - `Lebenslauf: vorhanden` (bei „Ja“; Datei erkannt)
   - `Lebenslauf: ergänzen` (bei „veraltet oder unvollständig“; Datei erkannt)
   - `Lebenslauf: aufbauen` (bei „Nein“)
   Bei „Ja“ bzw. „ergänzen“ auf die Datei warten, sie nach `basis/unterlagen/` kopieren und kurz anlesen. Ist sie eine gestaltete Datei (PDF/DOCX mit Layout), sie zusätzlich als **Design-Quelle** vormerken (für S5).
   Bei „aufbauen“ in einem Satz erklären: „Kein Problem. Je mehr Dokumente du mir gibst, desto weniger muss ich dich fragen. Den Rest klären wir im Gespräch.“
   → `lebenslauf_geklaert`

## B. Nachweise
3. Nach **mindestens einem Nachweis** fragen: Arbeitszeugnis oder Abschlusszeugnis; ersatzweise Schulzeugnis, Praktikumsbescheinigung oder Zertifikat. Bei `Lebenslauf: aufbauen` ausdrücklich dazusagen, dass jeder Nachweis beim Aufbau hilft (Zeiträume, Aufgaben, Arbeitgeber), und gezielt auch nach Dokumenten fragen, aus denen sich Stationen ablesen lassen: Arbeitsverträge, Praktikumsbescheinigungen, LinkedIn- oder Xing-Profil als PDF, alte Bewerbungen, ein Lebenslauf aus dem Portal der Arbeitsagentur.
4. Im Chat angehängte Dateien selbst nach `basis/unterlagen/` kopieren, jede kurz anlesen und einordnen. Nachweis erkannt → `nachweis_vorhanden`.
   Hat der Nutzer ausdrücklich **gar keinen** Nachweis (z. B. Schulabschluss im Ausland ohne Kopie): nachfragen, ob wirklich nichts davon vorliegt. Bleibt es dabei, `kriterium S2 nachweis_vorhanden uebersprungen` setzen und mit `punkt S2 "Kein Nachweis: <Grund>"` notieren. Alle Angaben laufen dann als [AS].

## C. Weitere Dokumente, einzeln abfragen
5. Frage: „Liegen dir weitere Dokumente vor?“ (Ja, ich lege sie gleich ab · Ja, frag mich die Arten einzeln ab (Empfehlung) · Nein, weiter). Bei `Lebenslauf: aufbauen` ist „einzeln“ die Empfehlung und wird besonders nahegelegt. Bei „Nein“ direkt zu D.
6. Bei „einzeln“ nacheinander je **eine** Frage zu jeder Art, die noch nicht vorliegt:
   1. weitere Arbeitszeugnisse
   2. Empfehlungsschreiben oder Referenzen
   3. Abschluss- und Notennachweise
   4. Zertifikate und Weiterbildungen
   5. eigene Anschreiben oder andere eigene Texte (für den Schreibstil in S6)
   6. Bewerbungsfoto
   7. Projektbelege, Abschlussarbeit, Portfolio- oder Live-Links, LinkedIn-PDF
   8. Stellenanzeigen, die dich reizen (auch alte)

   Antwortoptionen je Frage: „Ja, lege ich jetzt ab“ · „Habe ich nicht“ · „Später“.
7. **Jedes neue Dokument sofort einordnen** und den Nutzer direkt an dieser Stelle entscheiden lassen, wofür es genutzt wird (Mehrfachauswahl, Vorschlag vorausgewählt):
   - **Quelle für den Wissenspool** (immer sinnvoll; bei `aufbauen` zugleich Quelle für den Lebenslauf)
   - **Anhang der Mappe**, mit Position: „nach dem Lebenslauf an Stelle N“ (die aktuelle Anhangsliste dazu zeigen)
   - **Stilprobe** für S6 (nur eigene Texte)
   - **Design-Referenz** für S5 (gestaltete Dokumente)
   Die Entscheidung sofort im Inventar `basis/unterlagen/INVENTAR.md` festhalten (Datei · erkannt als · Belegkürzel · Verwendung · Anhang-Position).
   Sind alle Arten abgefragt: → `weitere_abgefragt`

## D. Design-Referenz
8. Frage: „Gibt es eine Vorlage, deren Optik dir gefällt? Das kann dein bisheriger Lebenslauf oder ein Anschreiben sein, ein Screenshot, eine PDF oder ein Link.“ (Mein bisheriger Lebenslauf/Anschreiben reicht · Ja, ich lege eine Vorlage ab · Nein, schlag mir etwas vor (Empfehlung bei `aufbauen`))
   - Abgelegte Vorlagen nach `basis/unterlagen/design-referenz/` (werden nie angehängt).
   - Hinweis in einem Satz: „Die Optik entsteht in S5 aus einer Recherche zu deinem Zielmarkt. Eine Vorlage fließt dort als ein Baustein ein, ist aber keine Pflicht.“
   → `design_referenz_abgefragt`

## E. Inventar bestätigen
9. Die Lebenslauf-Zeile und das Inventar als Tabelle zeigen (Datei · erkannt als · Belegkürzel · Verwendung · Anhang-Position) und fragen: „Fehlt noch etwas, oder kann ich loslegen?“ Kommen neue Dateien: zurück zu Punkt 7. Bei „loslegen“: → `inventar_bestaetigt`

Ende: `abschliessen S2`, direkt weiter mit S3.
