# Mappenwerk

Ein Plugin für Claude, das dich durch den Bewerbungsprozess begleitet: Du gibst einmal deine Unterlagen ein (einen fertigen Lebenslauf brauchst du nicht) und legst Design und Schreibstil fest. Danach bekommst du für jede Stelle, die du auswählst, eine fertige Bewerbungsmappe als PDF (Anschreiben, angepasster Lebenslauf, Anlagen).

- **Nichts wird automatisch versendet.** Du prüfst jede Mappe und bewirbst dich selbst.
- **Deine Daten bleiben bei dir.** Alle Unterlagen und Ergebnisse liegen in einem Ordner auf deinem Rechner.
- **Automatischer Log.** Jede gesehene und beworbene Stelle wird festgehalten. Das hilft bei der Nachweispflicht gegenüber der Arbeitsagentur.
- **Klare Regeln statt freier KI.** Es wird nur geschrieben, was in deinen Unterlagen belegt ist. Jedes Anschreiben wird auf Ähnlichkeit zu den vorherigen geprüft.

## Voraussetzungen
- Claude Desktop (Windows oder macOS)
- ein bezahlter Claude-Plan (Pro, Max, Team oder Enterprise)
- empfohlen: der Indeed-Konnektor für die automatische Stellensuche (wird am Ende des Onboardings angeboten, wenn deine erste Mappe steht)

## Installation (ca. 5 Minuten)

### Weg A: über GitHub (empfohlen, mit Updates)
1. Claude Desktop öffnen → **Customize** → **Plugins** → **Add marketplace**.
2. Eingeben: `Mari-Mori-Mitzambori/Mappenwerk`
3. Das Plugin **mappenwerk** installieren.
4. Optional **Sync automatically** einschalten, dann kommen Verbesserungen von selbst.

### Weg B: als Datei
1. `mappenwerk.zip` herunterladen (unter **Releases** oder direkt von mir).
2. Claude Desktop → **Customize** → **Plugins** → **Upload plugin** → ZIP auswählen.

## Loslegen
1. Auf deinem Rechner einen **leeren Ordner** anlegen, z. B. `Dokumente/Mappenwerk`.
2. In Claude Desktop einen neuen Chat öffnen und über **„+“ → „Ordner hinzufügen“** diesen Ordner verbinden.
3. `/start-mappenwerk` eingeben (oder einfach „Start Mappenwerk“ schreiben).

Claude richtet den Ordner ein und führt dich durch das Onboarding (10 Schritte, ca. 45–75 Minuten):
Unterlagen → Wissenspool und Lebenslauf → Zielprofil → Design → Schreibstil → Bauplan fürs Anschreiben → Probelauf → Feinschliff → Konnektoren.

- **Kein Lebenslauf?** Kein Problem. Claude baut ihn mit dir auf, aus deinen Zeugnissen und anderen Dokumenten und aus deinen Antworten. Alles landet gleichzeitig im Wissenspool.
- **Design mit Recherche:** Claude recherchiert, was in deinem Zielmarkt (Land, Branche, Rolle, Level) bei Bewerbungsunterlagen üblich und gerade angebracht ist, und schlägt dir drei klar verschiedene, auf dich zugeschnittene Entwürfe vor. Jeder Vorschlag sagt dir, warum er zu dir passt.
- **Apps erst am Ende:** Ob Indeed, LinkedIn, Gmail, Google Drive oder Trello angebunden werden sollen, fragt Claude erst, wenn deine erste Bewerbung steht.
Du kannst jederzeit unterbrechen. Im nächsten Chat mit demselben Ordner geht es an derselben Stelle weiter.

**Bereitlegen:** deinen Lebenslauf, falls du einen hast (PDF, Word oder Text), und mindestens ein Arbeits- oder Abschlusszeugnis. Ohne Lebenslauf helfen alle Dokumente, aus denen sich deine Stationen ablesen lassen (Zeugnisse, Praktikumsbescheinigungen, LinkedIn-PDF). Alles Weitere fragt Claude einzeln ab.

## Im Alltag
- **„Lauf starten“**: Stellen werden gesucht und bewertet, du bekommst eine Auswahlliste und wählst aus.
- **Anzeige oder Link in den Chat** (oder als Datei in `eingang/`): Die Stelle wird gesichert und bewertet.
- **„Ergänze im Pool: …“**: neues Wissen festhalten, z. B. ein Projekt oder ein Zertifikat.

Für jede gewählte Stelle landet die fertige Mappe in `fertig/`.

## Was Mappenwerk aus dem Internet lädt
Mappenwerk arbeitet mit den Dateien in deinem Ordner. Ein paar Dinge holt es dafür aus dem Netz, und zwar nur diese:

| Was | Woher | Wann und wozu |
|---|---|---|
| Python-Pakete `weasyprint`, `pypdf`, `pdfplumber`, `python-docx`, `fonttools` und das Programmpaket `poppler-utils` | PyPI bzw. die Paketquellen der Arbeitsumgebung | im Onboarding (S1) und beim Bau einer Mappe, falls sie fehlen; zum Lesen deiner Unterlagen und zum Erzeugen der PDF. Installiert wird in Claudes Arbeitsumgebung, nicht auf deinem Rechner. |
| Schriften (nur frei lizenziert: OFL, Apache, UFL) | Google Fonts, über `raw.githubusercontent.com/google/fonts` (Skript `werkzeuge/schrift_laden.py`) | nach deiner Designwahl (S5) bzw. wenn eine Schrift aus deinem Design fehlt. Die Schriften und ihre Lizenzdateien landen in `fonts/` in deinem Ordner. |
| Webseiten über die Websuche von Claude | öffentliche Seiten | Recherche zu Gestaltung im Zielmarkt (S5), Original-Link zu einer Stellenanzeige (`stellen-scan`), Website und Karriereseite der Firma für das Anschreiben (`bewerbung-schreiben`). Es werden nur Seiten gelesen, nichts abgeschickt. |
| Daten aus verbundenen Apps (z. B. Indeed, Gmail, Google Drive, Trello) | über die Konnektoren, die **du** in Claude verbindest | nur, wenn du sie am Ende des Onboarding (S10) oder später ausdrücklich verbunden hast. E-Mails werden nur als Entwurf angelegt, nie gesendet. |

Deine Unterlagen werden nirgendwohin hochgeladen. Sie bleiben in deinem Ordner und werden nur zur Bearbeitung in Claude eingelesen.

## Was wo liegt
| Wo | Was |
|---|---|
| Plugin | die Logik: Skills für Onboarding, Stellensuche, Anschreiben, Mappe und Wissenspool |
| dein Ordner | deine Daten: `basis/` (Unterlagen, Wissenspool, Profil, Stil, Design), `log/` (Verlauf), `arbeit/`, `fertig/` |

Bei einem Plugin-Update werden in deinem Ordner nur die Systemdateien erneuert (`CLAUDE.md`, `werkzeuge/`, `vorlagen/`, `config/status.py`). Deine Daten werden nie angefasst.

## Feedback
Anmerkungen und Kritik sind immer willkommen, als GitHub-Issue oder direkt per Nachricht.

## Lizenz
MIT, siehe [LICENSE](LICENSE). Du darfst Mappenwerk frei nutzen, verändern und weitergeben, solange der Lizenzhinweis erhalten bleibt.
