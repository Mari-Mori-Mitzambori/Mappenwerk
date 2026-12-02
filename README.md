# Bewerbungs-Agent

Ein Plugin für Claude, das dich durch den Bewerbungsprozess begleitet: Du gibst einmal deine Unterlagen ein und legst Design und Schreibstil fest. Danach bekommst du für jede Stelle, die du auswählst, eine fertige Bewerbungsmappe als PDF (Anschreiben, angepasster Lebenslauf, Anlagen).

- **Nichts wird automatisch versendet.** Du prüfst jede Mappe und bewirbst dich selbst.
- **Deine Daten bleiben bei dir.** Alle Unterlagen und Ergebnisse liegen in einem Ordner auf deinem Rechner.
- **Automatischer Log.** Jede gesehene und beworbene Stelle wird festgehalten. Das hilft bei der Nachweispflicht gegenüber der Arbeitsagentur.
- **Klare Regeln statt freier KI.** Es wird nur geschrieben, was in deinen Unterlagen belegt ist. Jedes Anschreiben wird auf Ähnlichkeit zu den vorherigen geprüft.

## Voraussetzungen
- Claude Desktop (Windows oder macOS)
- ein bezahlter Claude-Plan (Pro, Max, Team oder Enterprise)
- empfohlen: der Indeed-Konnektor für die automatische Stellensuche (wird im Onboarding angeboten)

## Installation (ca. 5 Minuten)

### Weg A: über GitHub (empfohlen, mit Updates)
1. Claude Desktop öffnen → **Customize** → **Plugins** → **Add marketplace**.
2. Eingeben: `Mari-Mori-Mitzambori/bewerbungs-agent`
3. Das Plugin **bewerbungs-agent** installieren.
4. Optional **Sync automatically** einschalten, dann kommen Verbesserungen von selbst.

### Weg B: als Datei
1. `bewerbungs-agent.zip` herunterladen (unter **Releases** oder direkt von mir).
2. Claude Desktop → **Customize** → **Plugins** → **Upload plugin** → ZIP auswählen.

## Loslegen
1. Auf deinem Rechner einen **leeren Ordner** anlegen, z. B. `Dokumente/Bewerbungs-Agent`.
2. In Claude Desktop einen neuen Chat öffnen und über **„+“ → „Ordner hinzufügen“** diesen Ordner verbinden.
3. `/bewerbungs-agent:start` eingeben (oder einfach „Start“ schreiben).

Claude richtet den Ordner ein und führt dich durch das Onboarding (10 Schritte, ca. 40–60 Minuten):
Unterlagen → Wissenspool → Zielprofil → Design → Schreibstil → Bauplan fürs Anschreiben → Probelauf → Feinschliff.
Du kannst jederzeit unterbrechen. Im nächsten Chat mit demselben Ordner geht es an derselben Stelle weiter.

**Bereitlegen:** Lebenslauf (PDF, Word oder Text) und mindestens ein Arbeits- oder Abschlusszeugnis. Alles Weitere fragt Claude einzeln ab.

## Im Alltag
- **„Lauf starten“**: Stellen werden gesucht und bewertet, du bekommst eine Auswahlliste und wählst aus.
- **Anzeige oder Link in den Chat** (oder als Datei in `eingang/`): Die Stelle wird gesichert und bewertet.
- **„Ergänze im Pool: …“**: neues Wissen festhalten, z. B. ein Projekt oder ein Zertifikat.

Für jede gewählte Stelle landet die fertige Mappe in `fertig/`.

## Was wo liegt
| Wo | Was |
|---|---|
| Plugin | die Logik: Skills für Onboarding, Stellensuche, Anschreiben, Mappe und Wissenspool |
| dein Ordner | deine Daten: `basis/` (Unterlagen, Wissenspool, Profil, Stil, Design), `log/` (Verlauf), `arbeit/`, `fertig/` |

Bei einem Plugin-Update werden in deinem Ordner nur die Systemdateien erneuert (`CLAUDE.md`, `werkzeuge/`, `vorlagen/`, `config/status.py`). Deine Daten werden nie angefasst.

## Feedback
Anmerkungen und Kritik sind immer willkommen, als GitHub-Issue oder direkt per Nachricht.
