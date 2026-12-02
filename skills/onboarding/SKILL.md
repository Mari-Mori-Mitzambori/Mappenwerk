---
name: onboarding
description: Ersteinrichtung von Mappenwerk in 10 Schritten (S1–S10) als Frage-Antwort-Dialog. Wird in jedem Chat an der offenen Stelle fortgesetzt, bis das Onboarding abgeschlossen ist.
---

# Onboarding – Steuerung

Das Onboarding besteht aus 10 Schritten. Jeder Schritt hat eine eigene Anleitung im Unterordner `schritte/` neben dieser Datei (im Plugin, nicht im Arbeitsordner) und feste Abschlusskriterien in `config/status.json`. Der Status wird **ausschließlich** mit `config/status.py` geändert, nie von Hand.

## Status lesen und schreiben
- Die Status-Dateien liegen im verbundenen Ordner. Mit Shell-Zugriff auf den Ordner die Befehle direkt dort ausführen (`python3`, unter Windows `py` bzw. `python`). Sonst `config/status.json` und `config/status.py` in die Arbeitsumgebung holen, den Befehl ausführen und die geänderte `status.json` **sofort** zurück in den Ordner schreiben. Vor jedem Befehl in der Arbeitsumgebung die aktuelle `status.json` aus dem Ordner holen und nie eine ältere Kopie weiterverwenden.
- Befehle (Pfad immer `config/status.json`):
  - `python3 config/status.py config/status.json zeigen`
  - `… start S3`
  - `… kriterium S3 wissenspool_erstellt` (optional mit dem Zusatz `uebersprungen`)
  - `… punkt S3 "Text"`
  - `… abschliessen S3`
  - `… zuruecksetzen S5`
- Meldet das Skript `STOPP`, die Meldung befolgen. Nie an einem STOPP vorbei arbeiten und nie die JSON-Datei direkt bearbeiten, um ein STOPP zu umgehen.

## Schleife (bei jedem Chat-Start und nach jedem Schritt)
1. `zeigen` → aktuellen Schritt ablesen.
2. `onboarding` = `abgeschlossen` → Onboarding beendet, normal arbeiten.
3. `start <aktueller Schritt>`.
4. Nur die Anleitung dieses Schritts lesen: `schritte/<Schritt>_*.md` neben dieser Datei.
5. Arbeiten. **Nach jedem erfüllten Kriterium sofort** `kriterium <Schritt> <Name>` setzen und den Status zurückschreiben. So bleibt bei einem Abbruch jeder Teilfortschritt erhalten. Bei Wiederaufnahme erfüllte Kriterien nicht wiederholen, sondern auf den vorhandenen Ergebnisdateien aufbauen.
6. Alle Kriterien erfüllt → Ergebnisdateien prüfen (vorhanden, nicht leer, JSON gültig) → `abschliessen <Schritt>`.
7. Weiter mit Punkt 1, ohne auf eine Aufforderung zu warten. Ausnahme: Der Schritt wartet auf eine Antwort oder Datei des Nutzers.

## Frage-Antwort-Prinzip (gilt in allen Schritten)
- **Eine Sache pro Frage.** Erst informieren (was als Nächstes kommt), dann genau eine Entscheidung abfragen, auf die Antwort warten und sie sofort in die Datei schreiben. Danach die nächste Frage.
- Fragen möglichst als Auswahl (AskUserQuestion: höchstens 4 Fragen pro Runde, je 2–4 Optionen, „Andere“ für Freitext). Sind mehr als 4 Optionen nötig, eine nummerierte Liste zeigen und um Nummern bitten.
- Jede Auswahlfrage enthält, wo sinnvoll, eine empfohlene Option (zuerst, mit „(Empfehlung)“) und immer einen Weg, zu überspringen oder etwas anderes zu sagen.
- Alternativen zeigen statt Fertiges vorzusetzen: Bei Design, Stil und Framework sieht der Nutzer immer mindestens zwei echte Alternativen.

## Regeln
- Die Reihenfolge ist fest. Kein Schritt beginnt, bevor der vorherige erledigt ist; das Skript erzwingt das.
- Pflichtkriterien lassen sich nicht überspringen. Optionale Kriterien (Liste `optional`) nur mit `uebersprungen` und nur unter der Bedingung, die in der Anleitung des Schritts steht; den Grund mit `punkt` notieren. (`nachweis_vorhanden` nur, wenn es wirklich keinen Nachweis gibt; `lebenslauf_aufgebaut` und `lebenslauf_bestaetigt` nur, wenn der Lebenslauf laut Inventar `vorhanden` ist.)
- Kriterien, die eine Entscheidung des Nutzers verlangen, nur nach seiner ausdrücklichen Antwort setzen, auch wenn er „mach einfach“ sagt. Dann einen klaren Vorschlag machen und nur „Passt so?“ fragen. Das sind: `lebenslauf_geklaert`, `lebenslauf_bestaetigt`, `inventar_bestaetigt`, `zielprofil_bestaetigt`, `anhaenge_festgelegt`, `aufbau_gewaehlt`, `design_gewaehlt`, `stil_gewaehlt`, `framework_bestaetigt`, `nutzer_freigabe`.
- Will der Nutzer einen früheren Schritt ändern: vorher in einem Satz sagen, welche Schritte dadurch erneut laufen, dann `zuruecksetzen <Schritt>`. Das setzt den Schritt, alle direkt und indirekt abhängigen Schritte aus `wirkt_auf` und den letzten Schritt zurück. Vorhandene Ergebnisdateien bleiben liegen und werden im erneuten Durchlauf überarbeitet, nicht neu begonnen.
- Anfragen außerhalb des Onboardings (z. B. „bewirb mich bei …“): in einem Satz erklären, dass erst das Onboarding fertig sein muss. Eine mitgeschickte Anzeige nach `stellen-scan` 1c in `eingang/` sichern (mit Link-Suche), aber noch nicht bewerten. Dann beim aktuellen Schritt weitermachen.
- Jede Nachricht im Onboarding beginnt mit der Fortschrittszeile, z. B. **Schritt 3/10 · Wissenspool**.
- Die Aufgabenliste zeigt die 10 Schritte; erledigte Schritte werden abgehakt.
- So viel wie möglich selbst ableiten, kurz bleiben, nichts erfinden. Angaben ohne Dokument bekommen [AS].

## Übersicht
| Schritt | Anleitung | Kriterien (alle Pflicht, außer markiert) | Ergebnis |
|---|---|---|---|
| S1 Start & Technik | `S1_start.md` | ordner_verbunden · struktur_vollstaendig · technik_bereit · system_erklaert | Struktur, Technik |
| S2 Unterlagen | `S2_unterlagen.md` | lebenslauf_geklaert · nachweis_vorhanden (optional) · weitere_abgefragt · design_referenz_abgefragt · inventar_bestaetigt | `basis/unterlagen/`, Lebenslauf-Weg im Inventar |
| S3 Wissenspool & Lebenslauf | `S3_wissenspool.md` | alle_dateien_gelesen · wissenspool_erstellt · lebenslauf_aufgebaut (optional) · lebenslauf_bestaetigt (optional) · lebenslauf_master_erstellt · widersprueche_notiert · bilanz_gezeigt | `wissenspool.md`, `lebenslauf.md` |
| S4 Ergänzungen & Zielprofil | `S4_ergaenzungen.md` | widersprueche_geklaert · zielprofil_bestaetigt · luecken_abgefragt · persoenlichkeit_abgefragt · persoenliches_abgefragt · anhaenge_festgelegt · profil_gespeichert · pool_aktualisiert | `profil.md`, Pool aktualisiert |
| S5 Design | `S5_design.md` | ausgangslage_erfasst · markt_recherchiert · aufbau_gewaehlt · richtungen_abgeleitet · entwuerfe_erstellt · vergleich_gezeigt · design_gewaehlt · schriften_abgelegt · design_gespeichert | `markt-recherche.md`, `design.json`, `fonts/` |
| S6 Schreibstil | `S6_stil.md` | weg_gewaehlt · probe_gezeigt · stil_gewaehlt · sperrliste_abgefragt · stil_gespeichert | `stil.md` |
| S7 Anschreiben-Framework | `S7_framework.md` | bloecke_abgefragt · feste_saetze_geklaert · framework_probe_gezeigt · framework_bestaetigt · framework_gespeichert | `anschreiben-framework.md` |
| S8 Probelauf | `S8_probelauf.md` | probestelle_erstellt · bewertung_erstellt · texte_erstellt · aehnlichkeit_geprueft · mappe_erstellt · mappe_geprueft · mappe_gesendet | Probe-Mappe |
| S9 Feinschliff | `S9_feinschliff.md` | feedback_eingeholt · aenderungen_gespeichert · nutzer_freigabe · referenz_gespeichert | `anschreiben-referenz.md` |
| S10 Konnektoren & Abschluss | `S10_abschluss.md` | dateien_vollstaendig · konnektoren_abgefragt · zusammenfassung_gezeigt · planung_angeboten | Konnektoren in `profil.md`, Status „abgeschlossen“ |
