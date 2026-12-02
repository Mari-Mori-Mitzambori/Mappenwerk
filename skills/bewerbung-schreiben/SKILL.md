---
name: bewerbung-schreiben
description: Schreibt für eine gewählte Stelle das Anschreiben nach dem persönlichen Framework und passt den Lebenslauf an. Nur mit Belegen aus dem Wissenspool.
---

# Bewerbung schreiben

Voraussetzung: Onboarding abgeschlossen (`config/status.json`) und die Stelle steht im Verlauf als `gewaehlt` (oder kam direkt vom Nutzer). Einzige Ausnahme ist der Probelauf in S8.

Eingang: `arbeit/<stelle>/bewertung.md`. Dazu lesen: `CLAUDE.md`, `basis/wissenspool.md`, `basis/lebenslauf.md`, `basis/stil.md`, `basis/anschreiben-framework.md`, `basis/profil.md`, `basis/design.json`, `log/anschreiben-index.json` und `basis/anschreiben-referenz.md` (im Probelauf noch nicht vorhanden). Der Block „Geklärt“ im Pool hat Vorrang vor allem.

**Grundsatz: Stil übernehmen, Text neu schreiben.** `stil.md`, das Framework und die Referenz legen Klang, Logik und Länge fest. Jeder Satz wird für diese Stelle neu formuliert. Wörtlich übernommen werden dürfen nur Sätze aus „Feste Sätze“ im Framework, in der dort erlaubten Anzahl.

## Modus
- **Normalmodus** (Stelle ab der Schwelle): keine Rückfragen. Was nicht belegt ist, wird weggelassen.
- **Abweichungsmodus** (Stelle unter der Schwelle oder K.-o., vom Nutzer gewählt): Die Antworten aus `pool-pflegen` §3 liegen in `arbeit/<stelle>/abweichung.md`. Sie bestimmen Aufhänger und Umgang mit Lücken (Framework-Abschnitt „Abweichungsmodus“).

## A. Unternehmen verstehen und Aufhänger finden
1. Website und Karriereseite kurz recherchieren (Produkt, Mission, Werte, aktuelle Vorhaben, Größe, Konzern, Börse). Nur prüfbare Fakten mit Quelle in `pruefung.md`.
2. Tonalität aus `bewertung.md` übernehmen; fehlt sie, nach `basis/stil.md` festlegen.
3. Im Pool unter „Netzwerk“ nach Kontakten zum Unternehmen schauen. Nur Freigegebenes verwenden.
4. **Aufhänger wählen:** genau ein konkreter Bezug zu dieser Stelle oder Firma (ein Wert, ein Produkt, ein Vorhaben, eine besondere Aufgabe der Anzeige), der zu einer belegten Station, Entscheidung oder Eigenschaft des Nutzers passt. Im Abweichungsmodus ist der Grund des Nutzers der Aufhänger. Der Aufhänger darf in `log/anschreiben-index.json` bei keinem anderen Brief stehen.

## B. Bausteine festlegen (vor dem Schreiben, in `pruefung.md` notieren)
1. **Einstiegstyp** aus den erlaubten Typen im Framework: der, der zur Anzeige am besten passt; bei Gleichstand der am längsten nicht genutzte laut Index. Nicht derselbe Typ wie im vorherigen Brief desselben Laufs.
2. **Belege:** die 3–4 wichtigsten Aufgaben der Anzeige den stärksten Pool-Belegen zuordnen. Bei gleicher Relevanz den Beleg nehmen, der in den letzten Briefen seltener vorkam.
3. **Softskill(s):** aus „Persönlichkeit“ und „Soft Skills mit Beleg“ den bzw. die, die die Anzeige am deutlichsten verlangt; Platzierung laut Framework.
4. **Formeln:** welche Formel aus dem Framework in welchem Absatz genutzt wird.
5. **Kernaussagen:** je genutzter Kernaussage aus `stil.md` eine andere Formulierungsvariante als im letzten Brief laut Index, angepasst an die Stelle.
6. **Lücken:** je Lücke laut Framework (Brückensatz-Muster aus `stil.md` · weglassen · offen mit Lernplan). Nie Erfahrung behaupten.

## C. Anschreiben schreiben
- Aufbau, Absatzanzahl und Länge laut Framework (Standard: 3 Absätze, 230–280 Wörter inklusive Anrede und Gruß; per Skript zählen).
- Den Aufhänger im ersten Absatz nach der gewählten Formel einbauen. Nie erklären, was das Unternehmen macht, und die Anzeige nicht nacherzählen.
- Begriffe der Anzeige aufgreifen, wo sie zu belegten Inhalten passen.
- Anrede, Gruß, Du/Sie laut `CLAUDE.md`. Betreff = Stellentitel wie in der Anzeige.
- Motivation nur aus dem Pool, aus `abweichung.md` und aus den Unternehmensfakten aus A.
- „wir“/„ich“ nach der Kennzeichnung im Pool. Zahlen nur wörtlich aus dem Pool.
- Sperrliste aus `stil.md` beachten. Sprache der Anzeige.
- **Kopfvariante:** aus dem Bewerbungsweg in `bewertung.md` (Portal/Formular → `kopf.portal`, sonst `kopf.email_druck` aus `design.json`), in `pruefung.md` notieren.

## D. Ähnlichkeit prüfen (Pflicht)
`python3 werkzeuge/aehnlichkeit.py arbeit/<stelle>/anschreiben.html`
- Vergleicht mit der Referenz und den letzten 15 Anschreiben (auch denen aus demselben Lauf).
- Bei STOPP: die gemeldeten Stellen umschreiben (anderer Satzbau, andere Variante, anderer Einstieg), nicht nur einzelne Wörter tauschen. Erneut prüfen, höchstens 3 Runden. Danach die verbleibenden Treffer in `pruefung.md` notieren und in der Zusammenfassung nennen.
- Ergebnis (OK bzw. Treffer) in `pruefung.md`.

## E. Initiativbewerbung (auf Wunsch)
- Ordner `arbeit/<datum>_<firma>_Initiativbewerbung/`, Datei `fertig/<datum>_<Firma>_Initiativbewerbung.pdf`.
- Betreff „Initiativbewerbung – [Bereich]“ (Bereich aus den Zielrollen).
- Tonalität nach Website/Karriereseite und Größe; Sie, außer das Unternehmen duzt Bewerbende erkennbar.
- Aufhänger aus der Recherche; Softskills als Angebot („die ich gern in Ihr Team einbringe“), nie „die Sie suchen“. Keine erfundenen Bedarfe.
- Im Verlauf mit Status `initiativ`.

## F. Lebenslauf anpassen
Basis ist `basis/lebenslauf.md`; bei Widerspruch gilt der Pool.
- Abschnitte in der Reihenfolge aus `design.json` (`reihenfolge`); Profil-Abschnitt nur, wenn `profil_abschnitt` = true.
- Titelzeile: passende Variante aus dem Pool, einzeilig.
- Profil: 3 Sätze, auf die Stelle zugespitzt, nur belegte Inhalte, nicht wortgleich mit dem Anschreiben.
- Kompetenzen nach Relevanz für die Anzeige ordnen; nichts Unbelegtes ergänzen.
- Pro Station höchstens 4 Stichpunkte, relevanteste zuerst; Formulierungen aus dem Pool.
- Alle Stationen und Daten bleiben stehen. Höchstens 2 Seiten.
- Was im Pool oder Profil unter „nie verwenden“ steht, bleibt draußen.

## G. Prüfen und ablegen
- `arbeit/<stelle>/pruefung.md`: Modus; Tonalität mit Begründung; Aufhänger mit Quelle; Einstiegstyp, Formeln, Kernaussage-Varianten; jede Aussage des Anschreibens mit Belegkürzel; Liste der Aussagen nur mit [AS]; Wortzahl; Ergebnis der Ähnlichkeitsprüfung; Kopfvariante.
- `anschreiben.html` und `lebenslauf.html` in `arbeit/<stelle>/` (das Layout macht `mappe-bauen`).
- Eintrag in `log/anschreiben-index.json` anhängen: `datum`, `stelle` (Ordner), `einstiegstyp`, `aufhaenger`, `belege` (Kürzel/Projekte), `kernaussage_varianten` (z. B. `{"K1": "b"}`), `feste_saetze` (Anzahl), `modus`.
- Ist ein E-Mail-Konnektor verbunden und gewünscht (`profil.md`): nach `mappe-bauen` einen **Entwurf** der Bewerbungs-E-Mail anlegen (Empfänger nur aus der Anzeige, Betreff = Stellentitel, kurzer Text im Stil des Anschreibens, nicht wortgleich). Nie senden. Kann der Konnektor keine Anhänge, im Entwurf vermerken, dass die PDF manuell angehängt werden muss.
