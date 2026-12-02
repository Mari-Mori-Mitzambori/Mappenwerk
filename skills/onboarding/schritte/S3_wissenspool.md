# S3 · Wissenspool und Lebenslauf

Ziel: `basis/wissenspool.md` und `basis/lebenslauf.md` sind aufgebaut. Liegt noch kein (vollständiger) Lebenslauf vor, entsteht er hier, aus den Dokumenten und aus den Angaben des Nutzers. Jede Angabe landet dabei gleichzeitig im Wissenspool.

Welcher Weg gilt, steht in der Lebenslauf-Zeile oben in `basis/unterlagen/INVENTAR.md` (aus S2):
- `vorhanden` → Teil A, dann direkt Teil C. Teil B entfällt.
- `ergänzen` → Teil A, Teil B nur für die Lücken (veraltete oder fehlende Stationen, fehlende Angaben), dann Teil C.
- `aufbauen` → Teil A, Teil B vollständig, dann Teil C.

## A. Wissenspool aus den Dokumenten (automatisch, keine Rückfragen)
1. Alle Dateien in `basis/unterlagen/` vollständig lesen (PDF-Text; Scans als Bild ansehen; DOCX; Bilder). Dateien, die im Inventar nur als „Design-Referenz“ markiert sind, und alles in `design-referenz/` gehören nicht in den Pool. → `alle_dateien_gelesen`
2. `basis/wissenspool.md` nach `vorlagen/wissenspool-vorlage.md` füllen: → `wissenspool_erstellt`
   - Belegkürzel zuordnen, Quellenzuordnung oben eintragen
   - Werdegang, Ausbildung, Projekte, Kompetenzen, Zertifikate, Sprachen, Engagement
   - Zeugnisse: Bewertungstendenz und kurze Kernzitate; Referenzpersonen
   - Soft Skills nur mit Beleg (Zeugnis, Empfehlung, Station); eigene Angaben dazu kommen in S4 als [AS] in „Persönlichkeit“
   - pro Aussage „wir“ (Team) oder „ich“ (eigen), wenn erkennbar; sonst als offen markieren
   - für die 3–5 stärksten Projekte je eine **Kernaussage** (was, eigener Anteil, Ergebnis) plus 2 unterschiedliche Formulierungen. Das sind Bausteine, keine festen Sätze.
   - „Bekannte Lücken“ aus typischen Anforderungen der wahrscheinlichen Zielrollen
   Bei `aufbauen` ist der Pool danach oft dünn. Das ist in Ordnung, Teil B füllt ihn.

## B. Lebenslauf aufbauen (nur bei `aufbauen` oder `ergänzen`)
Ab hier gilt das Frage-Antwort-Prinzip: eine Frage, warten, Antwort sofort in beide Dateien schreiben, dann die nächste Frage. Bei `vorhanden`: `kriterium S3 lebenslauf_aufgebaut uebersprungen` und `kriterium S3 lebenslauf_bestaetigt uebersprungen`, dazu `punkt S3 "Lebenslauf lag vor, kein Aufbau nötig"`, dann weiter mit Teil C. Diese beiden Kriterien dürfen **nur** in diesem Fall übersprungen werden.

3. **Gerüst aus den Dokumenten:** Aus dem Pool eine Zeitleiste rekonstruieren (Ausbildung und Stationen mit Zeitraum, Arbeitgeber, Ort, Rolle, Aufgaben laut Zeugnis). Jede Zeile trägt ihr Belegkürzel. Was fehlt oder unsicher ist, wird markiert (`[offen]`). Das Gerüst als `basis/lebenslauf.md` speichern und dem Nutzer kurz zeigen: „Das konnte ich aus deinen Dokumenten ablesen. Den Rest klären wir jetzt, Frage für Frage.“ Bei `ergänzen` stattdessen den vorhandenen Lebenslauf als Gerüst nehmen und nur die Lücken markieren.
4. **Interview**, in dieser Reihenfolge und nur zu dem, was noch `[offen]` ist oder fehlt. Wo möglich, Auswahloptionen aus dem Gerüst vorschlagen, damit der Nutzer nur bestätigt oder korrigiert:
   1. **Ausbildung:** Schule und Abschluss · Ausbildung oder Studium (Fach, Einrichtung, Zeitraum, Abschluss, Schwerpunkt, Abschlussarbeit)
   2. **Berufliche Stationen**, jede einzeln und von der jüngsten zur ältesten: erst Zeitraum, Arbeitgeber, Ort, Rolle bestätigen; dann „Was waren deine Hauptaufgaben?“; dann „Gab es ein Ergebnis oder etwas, worauf du stolz bist? Gern mit Zahl, wenn du eine kennst.“; dann bei Unklarheit „Hast du das allein oder im Team gemacht?“
   3. **Praktika, Nebenjobs, Ehrenamt** (eine Sammelfrage, dann je Eintrag kurz Zeitraum und Aufgabe)
   4. **Kompetenzen und Tools:** Vorschläge aus Pool und Stationen als Mehrfachauswahl, Ergänzung per Freitext; zu jedem Tool kurz das Niveau (Grundlagen · sicher · Expertin/Experte)
   5. **Sprachen** mit Niveau (Muttersprache · C2–A1 oder verhandlungssicher/fließend/Grundkenntnisse)
   6. **Zertifikate und Weiterbildungen** ohne Dokument
   7. **Zeitliche Lücken** über 3 Monate: neutral fragen („Was hast du zwischen … und … gemacht?“) und eine sachliche Formulierung für den Lebenslauf vorschlagen (z. B. Weiterbildung, Elternzeit, Pflege, Reise, berufliche Neuorientierung). Der Nutzer entscheidet, ob und wie es erscheint.
   Regeln für das Interview:
   - **Nichts erfinden.** Keine Zahl, kein Ergebnis, kein Tool ohne Aussage des Nutzers oder Beleg. „Weiß ich nicht“ ist eine gültige Antwort; dann bleibt der Punkt ohne Zahl.
   - Jede Antwort sofort **in den Pool** (mit [AS], bei Bestätigung eines Dokuments mit dessen Belegkürzel; „ich“/„wir“ beachten) **und in `basis/lebenslauf.md`** (Stichpunkte: Aktionsverb im Präteritum + was + Ergebnis; Claude formuliert, der Nutzer liefert die Fakten).
   - Bei langen Antworten die Stichpunkte vorschlagen und nur „Passt so?“ fragen.
   - Kurz halten: höchstens 4 Stichpunkte pro Station; ältere oder fachfremde Stationen knapper.
   Sind alle Punkte gefragt: → `lebenslauf_aufgebaut`
5. **Bestätigen:** `basis/lebenslauf.md` als Datei senden (noch ohne Design; die Gestaltung kommt in S5) und fragen: „Stimmt das so? Fehlt etwas?“ Korrekturen einarbeiten (auch in den Pool). Erst nach ausdrücklicher Zustimmung: → `lebenslauf_bestaetigt`

## C. Master-Lebenslauf und Bilanz
6. `basis/lebenslauf.md` als Master fertigstellen: Kopf, Profil (3 Sätze), Kompetenzen, Berufserfahrung (max. 4 Stichpunkte pro Station, Aktionsverb im Präteritum + was + Ergebnis), Ausbildung, Zertifikate, Sprachen, Engagement. Bei `vorhanden` aus dem abgelegten Lebenslauf und dem Pool; bei `aufbauen`/`ergänzen` auf dem bestätigten Stand aufbauen, ohne Inhalte zu verändern. Die Reihenfolge der Abschnitte in der Mappe legt erst S5 fest. → `lebenslauf_master_erstellt`
7. Jeden Widerspruch und jede Unklarheit (Daten, Titel, Zahlen, eigener Anteil) einzeln mit `punkt S3 "…"` festhalten. Auch wenn keine gefunden wurden: → `widersprueche_notiert`
8. Kurzbilanz an den Nutzer (Anzahl Stationen, Projekte, Kompetenzen; die 3 stärksten Belege; Anzahl offener Punkte; bei `aufbauen`/`ergänzen` zusätzlich: wie viele Angaben auf Dokumenten beruhen und wie viele auf eigenen Aussagen [AS]) und `basis/wissenspool.md` als Datei senden. Kein Volltext im Chat. → `bilanz_gezeigt`

Wiederaufnahme nach Abbruch: vorhandenen Pool und Lebenslauf prüfen und vervollständigen, nicht neu beginnen. Im Interview bei der ersten Station weitermachen, die noch `[offen]` enthält.
Ende: `abschliessen S3`, direkt weiter mit S4.
