# S1 · Start & Technik

Ziel: Ordner, Struktur und Technik sind bereit, und der Nutzer weiß, was ihn erwartet. **In diesem Schritt werden keine Schriften geladen** (die kommen erst nach der Designwahl in S5) und **keine Konnektoren abgefragt** (die kommen in S10, wenn die erste Bewerbung steht).

1. Den Arbeitsordner prüfen (Inhalt auflisten). Fehlt er: Skill `start-mappenwerk` Abschnitt 1 ausführen (Ordner finden, anfragen oder anlegen) und erst danach weitermachen. → `ordner_verbunden`
2. Struktur prüfen. Die Einrichtung macht der Skill `start-mappenwerk` aus der Ordner-Vorlage des Plugins. Fehlt trotzdem etwas laut `CLAUDE.md`: `start-mappenwerk` erneut ausführen, nichts von Hand nachbauen. `fonts/` bleibt leer. → `struktur_vollstaendig`
3. In der Arbeitsumgebung `weasyprint`, `pypdf`, `pdfplumber`, `python-docx`, `fonttools` und `poppler-utils` prüfen und fehlende installieren. Test: ein kleines HTML zu PDF rendern. Prüfen, ob Schriften ladbar sind: `python3 werkzeuge/schrift_laden.py --pruefen "Source Sans 3"`. Klappt das nicht, mit `punkt S1 "Schriften nicht ladbar: <Grund>"` notieren; S5 schlägt dann nur Schriften vor, die der Nutzer als Datei liefern kann. → `technik_bereit`
4. Eine Nachricht an den Nutzer:
   - Was das System macht (3 Sätze): Stellen finden, mit einer Punkteskala gegen belegtes Wissen bewerten und zur Auswahl zeigen; für gewählte Stellen Mappen als PDF bauen; nichts wird erfunden.
   - Die 10 Schritte als kurze Liste, zusammen ca. 45–75 Minuten (ohne vorhandenen Lebenslauf etwas länger). Hinweis: „Ich frage dich Schritt für Schritt, du entscheidest an jeder Stelle.“
   - „Du brauchst keinen fertigen Lebenslauf. Hast du keinen, bauen wir ihn gemeinsam auf.“
   - „Du kannst jederzeit unterbrechen. Im nächsten Chat geht es genau an dieser Stelle weiter.“
   - Datenschutz in einem Satz: Unterlagen und Ergebnisse werden im eigenen Ordner gespeichert; Claude liest sie nur zur Bearbeitung ein.
   - „Ich schicke nie selbst eine Bewerbung ab. Du prüfst jede Mappe und bewirbst dich selbst.“
   → `system_erklaert`

Ende: `abschliessen S1`, direkt weiter mit S2.
