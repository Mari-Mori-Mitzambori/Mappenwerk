# Version 3.1.3 (02.12.2026): Sync auslösen

- Keine inhaltlichen Änderungen. Versionssprung per Pull Request, damit Claude den Stand von 3.1.1 und 3.1.2 synchronisiert.

# Version 3.1.2 (02.12.2026): Befehl /start-mappenwerk

- Der Skill `start` heißt jetzt `start-mappenwerk`. Im Befehlsmenü steht damit `/start-mappenwerk` statt eines allgemeinen `/start`.
- Die `CLAUDE.md` der Ordnervorlage verweist auf den neuen Namen. Bestehende Arbeitsordner bekommen sie beim nächsten Start automatisch.

# Version 3.1.1 (02.12.2026): eindeutiger Startbefehl

- Mappenwerk startet mit „Start Mappenwerk“ (oder `/start-mappenwerk`) statt mit einem bloßen „Start“. So kommt es nicht mehr zu Verwechslungen mit anderen Plugins.

# Version 3.1 (02.12.2026): Mappenwerk als Plugin

- Neuer Name: **Mappenwerk** (vorher Bewerbungs-Agent).
- Als Claude-Plugin installierbar, per GitHub-Marketplace `Mari-Mori-Mitzambori/Mappenwerk` oder als ZIP-Upload.
- Neuer Skill `start`: richtet einen leeren Arbeitsordner selbst ein. Projektanweisungen und `START_HIER.md` entfallen.
- Updates: `start` erneuert im Arbeitsordner nur die Systemdateien (`CLAUDE.md`, `werkzeuge/`, `vorlagen/`, `config/status.py`, `config/version.txt`). Daten in `basis/`, `log/`, `arbeit/`, `fertig/` bleiben unberührt.
- Bestehende Ordner aus Version 3 funktionieren weiter: Ordner verbinden, `/mappenwerk:start` ausführen.

# Änderungen Version 3 (01.12.2026)

Grundlage: Kritik aus dem Testdurchlauf. Jeder Punkt wurde in To-dos zerlegt, gegen die vorhandenen Funktionen (Version 2) geprüft und umgesetzt.

## To-dos, Befund und Umsetzung

| # | To-do | Befund in Version 2 | Machbar? | Umsetzung in Version 3 |
|---|---|---|---|---|
| 1 | Keine fest geladenen Schriften | S1 lud fest Noto Sans/Serif/Mono (12 Dateien), `design-muster.md` erlaubte nur Noto | ja | S1 lädt keine Schriften mehr, `fonts/` bleibt leer. Neues Werkzeug `werkzeuge/schrift_laden.py` lädt freie Google-Fonts und macht variable Fonts statisch. Getestet mit 24 Familien. |
| 2 | Schriften erst nach der Designwahl ablegen, dann Regeln festschreiben | `design.json` mit Noto-Pfaden, Schriften schon vorher vorhanden | ja | S5 Teil E: erst nach der Wahl `schriften_abgelegt` und `design_gespeichert`. Vorschauen nutzen einen Arbeitsordner. |
| 3 | Frage-Antwort-System statt Sammellisten | S2 zeigte eine lange Liste auf einmal | ja | Neues Frage-Antwort-Prinzip im Onboarding-SKILL. S2: erst Pflicht, dann „Weitere Dokumente?“, dann jede Art einzeln mit sofortiger Einordnung (Pool · Anhang mit Position · Stilprobe · Design-Referenz). |
| 4 | Styling-Referenz einbeziehen, ATS-lesbar bleiben | keine Referenzanalyse; nur drei feste Grundmuster | ja | S2 Teil C fragt nach Design-Referenzen (`basis/unterlagen/design-referenz/`). S5 Teil A analysiert Schriften (`pdffonts`), Farben und Aufbau. Mehrspaltiges wird einspaltig. Neue ATS-Regeln in `CLAUDE.md` und `design-regeln.md`, ATS-Textprobe in `mappe-bauen`. |
| 5 | Drei Entwürfe: einer aus den Unterlagen, zwei bewusst anders | alle drei Muster nah am Original, gleiche Schriftfamilie | ja | `design-regeln.md`: A übernimmt den Charakter der Referenz, B und C müssen sich in 3 von 4 Merkmalen unterscheiden (Schrift, Farbton, Überschriften, Kopf) und dürfen nicht A's Schrift nutzen. Kuratierter Schriftenpool und Tabelle mit freien Entsprechungen (z. B. Calibri → Carlito). |
| 6 | Zweistufig: erst Wireframe, dann Gestaltung | nicht vorhanden | ja | `vorlagen/wireframes.md` (W1 Klassisch · W2 Kompakt · W3 Digital-minimal) als Blockskizzen in S5 Teil C. |
| 7 | Kopfzeile wählbar (digital ohne vollen Kopf) | Kopf immer voll, identisch | ja | Kopfvarianten voll · kompakt · minimal, getrennt für Portal und E-Mail/Druck. `stellen-scan` erfasst den Bewerbungsweg, `bewerbung-schreiben` wählt die Variante pro Stelle. |
| 8 | Reihenfolge Kompetenzen/Berufserfahrung wählbar, optional Web-Recherche | fest im Pool | ja | S5 Teil B (optionale Recherche) und Teil C (Auswahl). Die Reihenfolge steht in `design.json`. |
| 9 | Persönlichkeitsfrage umformulieren | „Was treibt dich an …? Gibt es etwas, das in keinem Dokument steht?“ | ja | S4 Punkt 4: zwei getrennte Fragen („Was macht dich aus, was schätzen andere und du an dir?“ · „Welche Softskills/Haltungen stehen in keinem Dokument?“), mit Vorschlägen aus den Zeugnissen. Neuer Pool-Abschnitt „Persönlichkeit“. |
| 10 | Punktesystem nur als Orientierung, Auswahl auch darunter | „trotzdem bewerben“ existierte, aber ohne gezielte Fragen; Lücken wurden weggelassen | ja | Einstufung jetzt empfohlen · beobachten · unter Schwelle. Neuer **Abweichungsmodus**: 1–3 gezielte Fragen (Motivation, Umgang je Lücke) in `pool-pflegen` §3; das Anschreiben greift sie auf (Framework-Abschnitt). |
| 11 | Erst Stellen ansehen, dann auswählen, dann Mappe | Mappen wurden ab 75 Punkten automatisch gebaut | ja | `stellen-scan` Schritt 6–7: Auswahlliste (`vorlagen/auswahl-vorlage.md`), der Nutzer wählt, erst dann Mappen. Geplante Läufe bauen keine Mappen mehr. |
| 12 | Anschreiben-Framework mit Bausteinen je Absatz | Aufbau fest; `stil.md` enthielt fertige Einstiegs- und Schlusssätze, die Referenz wurde als Vorlage genutzt | ja | Neuer Onboarding-Schritt **S7 Anschreiben-Framework** mit Auswahlthemen je Block (Einstieg, Softskills, fachlicher Teil, Lücken, Motivation, Referenz, Schluss), Formeln wie „[Wert des Unternehmens] + ‚ist auch mein …‘ + [Station als Beweis]“ und festen Sätzen nur auf ausdrücklichen Wunsch. Datei `basis/anschreiben-framework.md`. |
| 13 | Abwechslung zwischen den Anschreiben | Ursache gefunden: `stil.md` gab Einstieg und Schluss als feste Sätze vor, die Referenz-Notiz sagte „Aufbau übernehmen“. Messung an 4 Test-Mappen: je 2–3 wörtlich gleiche Sätze und 29–57 gleiche Wortfolgen (≥ 10 Wörter) zur Referenz. | ja | Neue Regel „Stil ist keine Textvorlage“. `stil.md` enthält Merkmale und Kernaussagen mit je 3 Varianten statt fester Sätze. Pro Brief ein eigener Aufhänger, rotierender Einstiegstyp, Beleg-Rotation über `log/anschreiben-index.json`. Neues Werkzeug `werkzeuge/aehnlichkeit.py` (STOPP bei wörtlichen Sätzen, gleichen Wortfolgen, gleichem Einstieg oder zu hoher Ähnlichkeit). Es erkennt die Test-Mappen zuverlässig als zu ähnlich. |
| 14 | Konnektoren abfragen (Indeed sicher, weitere) | Indeed wurde erst in S9 nur geprüft | ja | S1 Punkt 4: Indeed (dringend empfohlen), weitere Jobquellen, E-Mail-Entwürfe (nie senden), Tracker, Ablage. Der Stand steht in `profil.md`. |
| 15 | Sicherstellen, dass eine Stelle nicht doppelt vorgeschlagen wird | Grundregel war vorhanden (Link oder firma\|titel\|ort), aber Lücken: kein Abgleich innerhalb eines Laufs (jeder Suchbegriff lief zweimal), keine Normalisierung von „(m/w/d)“, Rechtsformen und Tracking-Parametern, nicht gewählte Stellen waren nicht vorgesehen, Abgleich nur „von Hand“. | ja | Neues Werkzeug `werkzeuge/verlauf.py`: normalisierter Abgleich gegen den gesamten Verlauf **und** innerhalb des Laufs, Ähnlichkeitsprüfung bei gleicher Firma, neue Status `vorgeschlagen` · `gewaehlt` · `nicht_gewaehlt`. Jede bewertete Stelle wird eingetragen und taucht nie wieder auf. |

## Neue Projektstruktur
```
Bewerbungs-Agent/
├─ CLAUDE.md · START_HIER.md · AENDERUNGEN.md
├─ config/       status.json (10 Schritte, Version 3) · status.py
├─ werkzeuge/    verlauf.py · aehnlichkeit.py · schrift_laden.py      (neu)
├─ basis/        (wird im Onboarding gefüllt) + unterlagen/ + unterlagen/design-referenz/ (neu)
├─ vorlagen/     design-regeln.md (ersetzt design-muster.md) · wireframes.md (neu)
│                anschreiben-framework-vorlage.md (neu) · auswahl-vorlage.md (neu)
│                stil-vorlage.md (überarbeitet) · profil-, wissenspool-, probestelle-vorlage.md
│                status-vorlage.json · status.py
├─ skills/       onboarding (S1–S10, neu: S7_framework.md, S10_abschluss.md)
│                stellen-scan · bewerbung-schreiben · mappe-bauen · pool-pflegen
├─ eingang/ (erledigt/) · arbeit/ · fertig/
├─ fonts/        leer bis zur Designwahl
└─ log/          verlauf.json · anschreiben-index.json (neu)
```

## Onboarding vorher → nachher
| Version 2 | Version 3 |
|---|---|
| S1 Start & Technik (+ Noto-Download) | S1 Start, Technik & **Konnektoren** (keine Schriften) |
| S2 Unterlagen (eine Liste) | S2 Unterlagen **Frage für Frage**, + Design-Referenz |
| S3 Wissenspool | S3 Wissenspool (Kernaussagen statt fertiger Sätze) |
| S4 Ergänzungen | S4 Ergänzungen + **Persönlichkeit** (neu formuliert) |
| S5 Design (3 Noto-Muster) | S5 Design: Referenz → Recherche → **Wireframe** → 3 Entwürfe → Wahl → erst dann Schriften |
| S6 Schreibstil | S6 Schreibstil (Merkmale statt Sätze) |
| – | **S7 Anschreiben-Framework** |
| S7 Probelauf | S8 Probelauf (+ Ähnlichkeitsprüfung) |
| S8 Feinschliff | S9 Feinschliff (Referenz = nur Stilbeispiel) |
| S9 Abschluss | S10 Abschluss |

## Hinweise
- Für einen bestehenden Testordner (Version 2) ist ein neues Onboarding nötig, weil sich Status-Schema, Schritte und Dateien geändert haben. Pool, Lebenslauf und Profil aus dem Testlauf können in S2/S3 wiederverwendet werden: einfach die Dateien aus dem alten `basis/` mit in die Unterlagen legen.
- Die Ähnlichkeitsgrenzen (8 Wörter je Satz, 10er-Wortfolgen, Ähnlichkeit ≤ 0,25) stehen oben in `werkzeuge/aehnlichkeit.py` und lassen sich dort anpassen.
- Freie Schriften kommen aus dem Google-Fonts-Repository auf GitHub. Ist es in der Arbeitsumgebung nicht erreichbar, meldet S1 das, und eigene Schriftdateien mit freier Lizenz können abgelegt werden.
