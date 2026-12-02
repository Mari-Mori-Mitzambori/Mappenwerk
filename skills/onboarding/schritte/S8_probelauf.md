# S8 · Probelauf

Ziel: eine vollständige Probe-Mappe zu einer fiktiven Stelle, in der alle Mechaniken einmal laufen: Bewertung, Framework, Ähnlichkeitsprüfung, Design und Mappe.

1. `vorlagen/probestelle-vorlage.md` nach den Füllregeln mit Profil und Pool füllen und als `arbeit/PROBE_<YYYY-MM-DD>_Musterhaus/anzeige.md` speichern. → `probestelle_erstellt`
2. Bewertung nach `stellen-scan` Schritt 4–5 als `bewertung.md` im selben Ordner (inkl. Bewerbungsweg „E-Mail“). Nicht in `log/verlauf.json` eintragen. → `bewertung_erstellt`
3. `bewerbung-schreiben` ausführen, mit `basis/stil.md` und `basis/anschreiben-framework.md` (eine Referenz gibt es noch nicht). Teil A ohne Website-Recherche, weil die Firma fiktiv ist; der Aufhänger kommt aus der Anzeige. Ergebnis: `anschreiben.html`, `lebenslauf.html`, `pruefung.md`. → `texte_erstellt`
4. `python3 werkzeuge/aehnlichkeit.py arbeit/PROBE_<…>/anschreiben.html` ausführen. Vergleichstexte gibt es noch kaum; das ist ein Funktionstest, der zeigen muss, dass das Skript läuft. Bei STOPP umschreiben. Ergebnis in `pruefung.md`. → `aehnlichkeit_geprueft`
5. `mappe-bauen` ausführen → `fertig/PROBE_<YYYY-MM-DD>_Musterhaus_<Rolle>.pdf`. → `mappe_erstellt`
6. Kontrolle nach `mappe-bauen` Schritt 3 und 5 (Seitenzahlen, Schriften, Anhänge, Optik, ATS-Textprobe). Fehler beheben, bevor das Kriterium gesetzt wird. → `mappe_geprueft`
7. PDF senden, dazu kurz: Punktzahl, gewählter Einstiegstyp und Aufhänger, welche Lücke wie überbrückt wurde, welche Aussagen nur [AS] haben. Dazu der Hinweis: „Im echten Betrieb bekommt jede Stelle einen eigenen Aufhänger und eigene Formulierungen. Die Probe zeigt den Stil, keine Textbausteine.“ → `mappe_gesendet`

Ende: `abschliessen S8`, direkt weiter mit S9.
