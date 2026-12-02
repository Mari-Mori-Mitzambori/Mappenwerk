---
name: start-mappenwerk
description: Startet Mappenwerk. Richtet den Arbeitsordner ein oder aktualisiert ihn und setzt Onboarding oder Alltag fort. Nutzen bei „Start Mappenwerk“ oder /start-mappenwerk und vor jeder Bewerbungsaufgabe.
---

# Start – Arbeitsordner einrichten, aktualisieren, weiterleiten

Das Plugin enthält die Logik (Skills). Die Daten des Nutzers liegen in **seinem** Arbeitsordner auf seinem Rechner, standardmäßig `Mappenwerk`. Dieser Skill sorgt dafür, dass der Ordner vollständig und auf dem Stand des Plugins ist, und leitet dann weiter.

Die Vorlage für den Arbeitsordner liegt neben dieser Datei in `ordner-vorlage/`. Ihre Version steht in `ordner-vorlage/config/version.txt`.

## 1. Ordner verbunden?
- Ist in diesem Chat kein Ordner verbunden: den Nutzer bitten, einen **leeren** Ordner (Empfehlung: `Mappenwerk` in „Dokumente“) anzulegen und über „+“ → „Ordner hinzufügen“ zu verbinden. Warten.
- Sind mehrere Ordner verbunden: den nehmen, der `config/status.json` enthält. Gibt es keinen solchen, fragen, welcher der Arbeitsordner sein soll.

## 2. Neu einrichten (Ordner enthält kein `config/status.json`)
1. Den gesamten Inhalt von `ordner-vorlage/` in den Arbeitsordner kopieren. Vorhandene Dateien des Nutzers nicht überschreiben.
2. `vorlagen/status-vorlage.json` als `config/status.json` in den Arbeitsordner kopieren.
3. Einmal auflisten und prüfen, dass `CLAUDE.md`, `config/status.json`, `config/status.py`, `config/version.txt`, `werkzeuge/`, `vorlagen/`, `log/verlauf.json` und `log/anschreiben-index.json` vorhanden sind.
4. Dem Nutzer in einem Satz sagen: „Dein Arbeitsordner ist eingerichtet. Deine Unterlagen bleiben dort, auf deinem Rechner.“

## 3. Aktualisieren (Ordner ist schon eingerichtet)
1. `config/version.txt` im Arbeitsordner mit `ordner-vorlage/config/version.txt` vergleichen. Fehlt die Datei im Ordner, gilt sie als veraltet.
   - **Ordner aus der Zeit vor Version 1** (Feld `"version"` in `config/status.json` ist nicht `1`, oder `version.txt` beginnt mit `3.`): Diese Ordner stammen aus der Testphase, ihr Onboarding hat andere Schritte. Nichts überschreiben. Dem Nutzer in zwei Sätzen sagen, dass Mappenwerk mit Version 1 neu gestartet ist, und empfehlen, einen neuen leeren Ordner zu verbinden; seine Unterlagen aus `basis/unterlagen/` kann er dort in S2 wieder ablegen. Auf seine Antwort warten.
2. Weicht die Plugin-Version ab (und der Ordner ist ab Version 1): **nur diese Systemdateien** aus `ordner-vorlage/` überschreiben:
   - `CLAUDE.md`
   - alles in `werkzeuge/`
   - alles in `vorlagen/`
   - `config/status.py`
   - `config/version.txt`
3. **Nie anfassen:** `basis/`, `arbeit/`, `eingang/`, `fertig/`, `fonts/`, `log/`, `config/status.json`. Das sind die Daten des Nutzers.
4. Dem Nutzer in einer Zeile sagen: „Mappenwerk auf Version X aktualisiert.“ Ist der Status (`config/status.json`) mit der neuen Version nicht mehr lesbar, nichts selbst umbauen. Dem Nutzer den Fehler nennen und fragen, wie er weitermachen will.

## 4. Weiterleiten
1. `CLAUDE.md` im Arbeitsordner lesen und für den Rest des Chats befolgen.
2. `python3 config/status.py config/status.json zeigen` ausführen (wie in `CLAUDE.md` unter „Arbeitsweise mit dem Ordner“ beschrieben).
3. Onboarding nicht `abgeschlossen` → Skill `onboarding` beim `aktueller_schritt` fortsetzen.
4. Onboarding `abgeschlossen` → das tun, worum der Nutzer gebeten hat. Hat er nur „Start Mappenwerk“ gesagt: kurz die drei Befehle für den Alltag nennen („Lauf starten“ · Anzeige oder Link schicken · „Ergänze im Pool: …“) und fragen, womit es losgehen soll.

## Skills dieses Plugins
- `onboarding`: Ersteinrichtung in 10 Schritten
- `stellen-scan`: Stellen suchen, Doppelte aussortieren, bewerten, Auswahlliste
- `bewerbung-schreiben`: Anschreiben nach dem Framework, angepasster Lebenslauf
- `mappe-bauen`: alles zu einer PDF zusammenführen
- `pool-pflegen`: Wissen ergänzen, neu bewerten, Abweichungsmodus
