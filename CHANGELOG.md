# Version 1.2.0 (28.12.2026)

- Neuer Skill `postfach` (freiwillig, nur Windows): holt Suchmails der Jobportale per IMAP, auch bei Anbietern ohne Konnektor wie GMX oder WEB.DE, wertet die Stellen aus und legt Bewerbungen als Entwurf im Postfach ab. Nichts wird versendet oder gelöscht.
- Neue Werkzeuge in `werkzeuge/postfach/`: Brücke für den PC, `mail.py` und Anleitung `LIESMICH.md`. Einstellungen stehen in `postfach/config.json` im Arbeitsordner und bleiben bei Updates erhalten; das Passwort liegt nur verschlüsselt im Windows-Konto.
- Automatische Mappen sind voreingestellt aus und werden beim Einrichten ausdrücklich abgefragt.
- Onboarding S10, Profil-Vorlage und README: Hinweis auf die Postfach-Brücke.

# Version 1.1.0 (28.12.2026)

- `pool-pflegen`: neuer Abschnitt „Ausrichtung schärfen“ („Passt meine Richtung?“): Fragerunden zu Lust und Können, Belegen, Selbstbild und Außenbild, rotem Faden und Chancen je Bereich. Das Ergebnis fließt in Profil, Suchbegriffe, Lebenslauf und Pool.
- Onboarding S4: Ausrichtung in ein bis zwei Sätzen, Gehaltsrahmen, Reisebereitschaft, was in der letzten Rolle gefehlt hat, Umgang mit vertraulichen Arbeiten.
- `bewerbung-schreiben`: Wirkung ehrlich benennen (ersetzt, vermieden, eingespart; Testergebnisse mit Einschränkung; eigener Anteil), Vielseitigkeit nie ohne Zweck, Profil beginnt mit dem Nutzen, kurze Kompetenzbegriffe, optionaler Abschnitt „Tools“.
- `mappe-bauen`: Kopf mit Foto ohne absolute Platzierung, erweiterte ATS-Textprobe (Name am Anfang, keine zerlegten Überschriften), optionale Anhänge nur mit Zustimmung.
- `stellen-scan`: Reisen, Gehalt und Arbeitsmodell als Hinweis; keine Vermutungen aus privaten Umständen.
- Vorlagen: Profil (Ausrichtung, Gehalt, Reisen, optionale Anhänge) und Wissenspool (roter Faden, Vertrauliches, eigener Anteil, „Fürs Gespräch“).

# Version 1.0.4 (08.12.2026)

- `bewerbung-schreiben`: Werte- und Produktsignal aus der Recherche als Grundlage für „warum diese Stelle“; Autor-Prinzip (Input des Nutzers ist Inhalt, keine Textvorgabe); neue Gesamtbild-Prüfung von Anschreiben und Lebenslauf (keine Kennzahl in beiden); Zeile „Beispielprojekt“ unter einem Stichpunkt; Fettdruck nur als vollständige Aussage; bedingte Lebenslauf-Abschnitte aus `design.json`.
- `mappe-bauen`: Abstände aus `design.json` (`abstaende_pt`), Stationen nie über den Seitenumbruch trennen, geschützte Leerzeichen zwischen Zahl und Einheit.
- `stellen-scan`: Werte-Signal je Stelle als Hinweis in der Auswahlliste (ohne Punkte).
- `aehnlichkeit.py`: Feste Sätze werden vor dem Wortfolgen- und Ähnlichkeitsvergleich herausgenommen. Bisher meldeten zwei aufeinanderfolgende feste Sätze fälschlich einen STOPP.
- Framework-Vorlage: Gesamtbild und Autor-Prinzip im Rahmen.

# Version 1.0.3 (02.12.2026)

- `start-mappenwerk`: Claude findet den Arbeitsordner selbst oder legt `Dokumente/Mappenwerk` nach Zustimmung an. Ohne Desktop-App gibt es einen klaren Hinweis statt einer Warteschleife. In einen nicht leeren Ordner wird nichts mehr hineinkopiert; Claude schlägt einen Unterordner vor.
- README: Installationsschritte wie in der deutschen Desktop-App (Plugins → Hinzufügen → Marketplace hinzufügen → Aus einem Repository), neuer Einstieg ohne manuelles Ordneranlegen.

# Version 1.0.2 (02.12.2026)

- `plugin.json`: `displayName` „Mappenwerk“ und `icon` (`./.claude-plugin/icon.png`) eingetragen.

# Version 1.0.1 (02.12.2026)

- MIT-Lizenz ergänzt (`LICENSE`, Feld `license` in `plugin.json`).
- README: neuer Abschnitt „Was Mappenwerk aus dem Internet lädt“ (Python-Pakete, Schriften von Google Fonts, Websuche, Konnektoren).

# Version 1.0.0 (02.12.2026)

Neuer Startpunkt von Mappenwerk. Frühere Testversionen (bis 3.1.3) sind damit abgelöst. Arbeitsordner aus der Testphase werden nicht weitergeführt; der Skill `start-mappenwerk` empfiehlt dafür einen neuen leeren Ordner.

## Was Mappenwerk kann
- `/start-mappenwerk` (oder „Start Mappenwerk“) richtet einen leeren Arbeitsordner ein und führt durch das Onboarding in 10 Schritten.
- Stellensuche und Bewertung gegen den Wissenspool, Auswahlliste, angepasster Lebenslauf und Anschreiben nach persönlichem Framework, fertige Mappe als ATS-lesbare PDF. Nichts wird automatisch versendet.

## Neu gegenüber der Testphase
- **Lebenslauf vorhanden oder aufbauen (S2, S3):** Zu Beginn fragt Claude, ob es einen Lebenslauf gibt (vorhanden · veraltet/unvollständig · noch keiner). Ohne Lebenslauf rekonstruiert Claude ihn aus den Dokumenten und ergänzt ihn im Interview, Frage für Frage. Jede Antwort landet gleichzeitig im Wissenspool. Bei vorhandenem Lebenslauf entfällt dieser Teil. Ein Nachweis ist nur noch Pflicht, wenn es einen gibt.
- **Konnektoren am Ende (S10):** Indeed, weitere Jobquellen wie LinkedIn, E-Mail (Gmail/Outlook), Ablage und Kalender (Google Drive/Kalender, OneDrive) und Tracker werden erst abgefragt, wenn die erste Bewerbung steht. S1 heißt jetzt „Start & Technik“.
- **Design aus einer Marktrecherche (S5):** Pflichtrecherche zu Konventionen im Zielland, Erwartungen in Branche und Rolle, aktuellen Trends, dem Erscheinungsbild typischer Zielarbeitgeber und dem Level. Daraus entstehen drei eigenständige Designrichtungen mit Namen, Leitidee und Herleitung, die sich in mindestens 5 von 7 Merkmalen unterscheiden. Freie Schriftwahl aus Google Fonts statt festem Schriftenpool; Gewohnheitsschriften nur mit Begründung.
