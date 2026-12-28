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
   - Zusätzlich das **Werte- und Produktsignal** notieren: Aussagen zu Menschlichkeit, Teamzusammenhalt, Glaube an das eigene Produkt oder Mehrwert für Mensch und Umwelt (kurz wörtlich + Quelle). Daraus entsteht die Begründung, warum diese Stelle und dieses Unternehmen. Gibt es kein Signal, in `pruefung.md` vermerken und den Nutzer in der Zusammenfassung darauf hinweisen.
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
- Aufbau, Absatzanzahl und Länge laut Framework (ohne Angabe: 3 Absätze, 230–280 Wörter inklusive Anrede und Gruß; per Skript zählen). Das Anschreiben passt immer auf genau 1 Seite.
- **Autor-Prinzip:** Was der Nutzer an Ideen und Formulierungen liefert, ist Inhalt, keine Textvorgabe. Claude bewertet den Input, setzt ihn passend ein und formuliert im Stil aus `stil.md` neu, statt Sätze zu stapeln.
- Den Aufhänger im ersten Absatz nach der gewählten Formel einbauen. Nie erklären, was das Unternehmen macht, und die Anzeige nicht nacherzählen.
- Begriffe der Anzeige aufgreifen, wo sie zu belegten Inhalten passen.
- Anrede, Gruß, Du/Sie laut `CLAUDE.md`. Betreff = Stellentitel wie in der Anzeige.
- Motivation nur aus dem Pool, aus `abweichung.md` und aus den Unternehmensfakten aus A.
- „wir“/„ich“ nach der Kennzeichnung im Pool. Zahlen nur wörtlich aus dem Pool.
- **Wirkung ehrlich benennen:** „ersetzt“, „vermieden“ und „eingespart“ sind verschiedene Aussagen; nur schreiben, was belegt ist. Ergebnisse aus Tests oder Studien als solche kennzeichnen, mit der wichtigsten Einschränkung. War eine Agentur oder ein Team beteiligt, nur den eigenen Anteil als eigenen nennen. Vertrauliches laut Pool bleibt draußen.
- Vielseitigkeit nie ohne Zweck nennen: Jedes Bild und jede Selbstbeschreibung beantwortet „wofür?“. Einen Richtungswechsel als nächsten Schritt erklären, den bisherigen Bereich nie abwerten.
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
- Profil: 3 Sätze, auf die Stelle zugespitzt; Satz 1 sagt, was der Nutzer für Team oder Kunden tut, nicht nur, was er ist; nur belegte Inhalte, nicht wortgleich mit dem Anschreiben.
- Kompetenzen nach Relevanz für die Anzeige ordnen; nichts Unbelegtes ergänzen. Kurze Begriffe statt ausformulierter Tätigkeiten. Viele Tools stehen besser gesammelt in einem eigenen Abschnitt „Tools“ (höchstens 4 Zeilen, wenn in `design.json` → `reihenfolge` vorgesehen); die Kompetenzen zeigen dann, was jemand kann, die Tools, womit.
- Pro Station höchstens 4 Stichpunkte, relevanteste zuerst; Formulierungen aus dem Pool. Ein Projekt darf als eigene Zeile „Beispielprojekt · …“ unter einem Stichpunkt stehen, statt einen eigenen Stichpunkt zu belegen.
- Fettdruck in Stichpunkten nur, wenn `design.json` ihn vorsieht, und dann nur für einen Bereich, der allein gelesen eine vollständige Aussage ist (nie nur eine Zahl).
- Abschnitte aus `design.json` → `bedingte_abschnitte` (z. B. Engagement nur bei passendem Branchenbezug) nur aufnehmen, wenn die Bedingung für die Stelle erfüllt ist.
- Alle Stationen und Daten bleiben stehen. Höchstens 2 Seiten.
- Was im Pool oder Profil unter „nie verwenden“ steht, bleibt draußen.

## G. Prüfen und ablegen
- **Gesamtbild prüfen:** Anschreiben und Lebenslauf nebeneinander lesen, als ein Text aus einem Fluss. Das Anschreiben erzählt und begründet, der Lebenslauf trägt Fakten und Zahlen. Keine Kennzahl steht in beiden; gleiche Fakten nie im selben Wortlaut. Treffer umschreiben und in `pruefung.md` notieren.
- `arbeit/<stelle>/pruefung.md`: Modus; Tonalität mit Begründung; Aufhänger mit Quelle; Einstiegstyp, Formeln, Kernaussage-Varianten; jede Aussage des Anschreibens mit Belegkürzel; Liste der Aussagen nur mit [AS]; Wortzahl; Ergebnis der Ähnlichkeitsprüfung; Kopfvariante.
- `anschreiben.html` und `lebenslauf.html` in `arbeit/<stelle>/` (das Layout macht `mappe-bauen`).
- Eintrag in `log/anschreiben-index.json` anhängen: `datum`, `stelle` (Ordner), `einstiegstyp`, `aufhaenger`, `belege` (Kürzel/Projekte), `kernaussage_varianten` (z. B. `{"K1": "b"}`), `feste_saetze` (Anzahl), `modus`.
- Ist ein E-Mail-Konnektor verbunden und gewünscht (`profil.md`): nach `mappe-bauen` einen **Entwurf** der Bewerbungs-E-Mail anlegen (Empfänger nur aus der Anzeige, Betreff = Stellentitel, kurzer Text im Stil des Anschreibens, nicht wortgleich). Nie senden. Kann der Konnektor keine Anhänge, im Entwurf vermerken, dass die PDF manuell angehängt werden muss.
