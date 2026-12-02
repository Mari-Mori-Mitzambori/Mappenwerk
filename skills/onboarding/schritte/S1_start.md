# S1 · Start, Technik & Konnektoren

Ziel: Ordner, Struktur und Technik sind bereit, die nötigen Konnektoren sind geklärt, und der Nutzer weiß, was ihn erwartet. **In diesem Schritt werden keine Schriften geladen.** Schriften kommen erst nach der Designwahl in S5.

1. Den verbundenen Ordner prüfen (Inhalt auflisten). Fehlt er: den Nutzer bitten, über „+“ → „Ordner hinzufügen“ den Arbeitsordner zu verbinden, und warten. → `ordner_verbunden`
2. Struktur prüfen. Die Einrichtung macht der Skill `start-mappenwerk` aus der Ordner-Vorlage des Plugins. Fehlt trotzdem etwas laut `CLAUDE.md`: `start-mappenwerk` erneut ausführen, nichts von Hand nachbauen. `fonts/` bleibt leer. → `struktur_vollstaendig`
3. In der Arbeitsumgebung `weasyprint`, `pypdf`, `pdfplumber`, `python-docx`, `fonttools` und `poppler-utils` prüfen und fehlende installieren. Test: ein kleines HTML zu PDF rendern. Prüfen, ob Schriften ladbar sind: `python3 werkzeuge/schrift_laden.py --pruefen "Source Sans 3"`. Klappt das nicht, mit `punkt S1 "Schriften nicht ladbar: <Grund>"` notieren; S5 schlägt dann nur Schriften vor, die der Nutzer als Datei liefern kann. → `technik_bereit`
4. **Konnektoren abfragen**, eine Frage pro Konnektor. Vorher selbst prüfen, was in der Sitzung schon verbunden ist (vorhandene Tools; sonst mit der Konnektor-Suche der Sitzung). Kurz erklären, wofür jeder Konnektor dient:
   - **Indeed (dringend empfohlen):** automatische Stellensuche. Ist er verbunden, kurz bestätigen. Fehlt er, anbieten, ihn zu verbinden (Konnektor-Vorschlag anzeigen), und warten oder auf Wunsch ohne ihn weitermachen. Ohne Indeed bewertet Claude nur Anzeigen aus `eingang/` und dem Chat.
   - **Weitere Jobquellen (optional):** in der Konnektor-Suche nach weiteren Jobbörsen suchen (z. B. StepStone, LinkedIn, Arbeitsagentur). Nur anbieten, was es tatsächlich gibt.
   - **E-Mail (optional, z. B. Gmail oder Outlook):** Claude legt zu jeder Mappe einen Entwurf der Bewerbungs-E-Mail an. Gesendet wird nie, der Nutzer prüft und sendet selbst.
   - **Tracker (optional, z. B. Trello oder Notion):** eine Karte bzw. Zeile pro gewählter Stelle mit Link, Status und Fälligkeit.
   - **Ablage (optional, z. B. Google Drive oder OneDrive):** Unterlagen direkt von dort übernehmen.
   Die Antworten (verbunden · gewünscht, noch nicht verbunden · nicht gewünscht) mit `punkt S1 "Konnektoren: …"` notieren; sie wandern in S4 in `basis/profil.md`. → `konnektoren_abgefragt`
5. Eine Nachricht an den Nutzer:
   - Was das System macht (3 Sätze): Stellen finden, mit einer Punkteskala gegen belegtes Wissen bewerten und zur Auswahl zeigen; für gewählte Stellen Mappen als PDF bauen; nichts wird erfunden.
   - Die 10 Schritte als kurze Liste, zusammen ca. 45–60 Minuten. Hinweis: „Ich frage dich Schritt für Schritt, du entscheidest an jeder Stelle.“
   - „Du kannst jederzeit unterbrechen. Im nächsten Chat geht es genau an dieser Stelle weiter.“
   - Datenschutz in einem Satz: Unterlagen und Ergebnisse werden im eigenen Ordner gespeichert; Claude liest sie nur zur Bearbeitung ein.
   - „Ich schicke nie selbst eine Bewerbung ab. Du prüfst jede Mappe und bewirbst dich selbst.“
   → `system_erklaert`

Ende: `abschliessen S1`, direkt weiter mit S2.
