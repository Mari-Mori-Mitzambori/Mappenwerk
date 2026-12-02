---
name: pool-pflegen
description: "Ergänzt oder korrigiert den Wissenspool („Ergänze im Pool: …“), bewertet betroffene Stellen neu und bereitet Stellen unter der Schwelle für den Abweichungsmodus vor."
---

# Pool pflegen

Voraussetzung: Onboarding abgeschlossen; während des Onboardings nur innerhalb von S4 und S9 verwenden.

Auslöser: „Ergänze im Pool: …“, neue Datei in `basis/unterlagen/`, Antwort auf eine Lücken-Frage, Wahl einer Stelle unter der Schwelle, Feinschliff im Onboarding.

## 1. Neues Wissen aufnehmen
1. Aussage in den passenden Abschnitt von `basis/wissenspool.md` einordnen (Werdegang, Projekt, Kompetenz, Soft Skill, Persönlichkeit, Motivation, Netzwerk …).
2. Beleg festlegen: mit Dokument → Dokument nach `basis/unterlagen/` (und ins Inventar), passendes Kürzel; ohne Dokument → [AS].
3. Pro Aussage festhalten: eigene Leistung („ich“) oder Teamleistung („wir“); Zahlen nur, wenn der Nutzer sie nennt.
4. Fehlt etwas Entscheidendes (eigener Anteil, Zeitraum, Zahl), genau eine kurze Rückfrage; sonst ohne die Angabe aufnehmen.
5. Widerspricht es dem Pool: kurz nachfragen, die Entscheidung mit Datum unter „Geklärt“ festhalten.
6. Passt es in den Lebenslauf (neue Station, Zertifikat, Kompetenz), auch `basis/lebenslauf.md` aktualisieren.
7. Neue starke Belege oder Eigenschaften: in `basis/stil.md` als Kernaussage mit mindestens 3 Formulierungsvarianten ergänzen, wenn sie in Anschreiben genutzt werden sollen.
8. Eine wiederkehrende Lücke ist geschlossen → aus „Bekannte Lücken“ streichen.
9. Eintrag im „Änderungsprotokoll“: Datum, was, Quelle.

## 2. Neu bewerten
- Betrifft die Ergänzung Stellen mit Status `vorgeschlagen` oder `beobachten`, die noch nicht beworben sind: mit `stellen-scan` Schritt 4–5 neu bewerten.
- Neue und alte Punktzahl über `werkzeuge/verlauf.py … eintragen` festhalten (das Skript schreibt die Historie mit).
- Neu bewertete Stellen in einer kurzen Liste zeigen und fragen, ob eine davon gewählt wird. Ohne Auswahl wird keine Mappe gebaut.

## 3. Abweichungsmodus vorbereiten (Stelle unter der Schwelle oder K.-o. gewählt)
Die Punktzahl ist eine Orientierung. Der Nutzer darf jede Stelle wählen. Dann muss das Anschreiben Lücken und Motivation bewusst aufgreifen.
1. Die größten 1–3 Lücken aus `bewertung.md` nennen und **1–3 gezielte Fragen** stellen, eine nach der anderen (Freitext, überspringen möglich):
   - „Was reizt dich an genau dieser Stelle bzw. diesem Unternehmen?“
   - je wichtigster Lücke: „Zu [Anforderung] steht nichts im Pool. Hast du dazu etwas: Erfahrung, Lernweg, Nebenprojekt? Oder wie möchtest du damit umgehen?“ (Optionen: ich habe etwas · offen ansprechen, ich lerne es · weglassen)
   - bei K.-o. wegen Profilgrenzen (Region, Level): „Soll das Profil dauerhaft angepasst werden oder nur für diese Stelle gelten?“ (Ja → `basis/profil.md` ändern; Nein → nur diese Stelle)
2. Die Antworten in `arbeit/<stelle>/abweichung.md` speichern (Lücke · Antwort · gewünschter Umgang · Motivation in eigenen Worten).
3. Verallgemeinerbares Wissen aus den Antworten (Fähigkeit, Erfahrung, Motivation, Branchenbezug, Kontakt) nach Schritt 1 in den Pool aufnehmen; nur Fakten, keine einmaligen Wünsche.
4. Im Verlauf: Status `gewaehlt`, `grund` mit Punktzahl, Lücken und der Begründung des Nutzers.
5. `bewerbung-schreiben` im Abweichungsmodus und danach `mappe-bauen` ausführen; Status danach `mappe (manuell)`. In der Zusammenfassung die offenen Lücken und den gewählten Umgang nennen.

## 4. Abschluss
Kurze Rückmeldung: was ergänzt wurde (1–3 Zeilen), welche Stellen neu bewertet wurden (alt → neu), welche Mappen entstanden sind.
