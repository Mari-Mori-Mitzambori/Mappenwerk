# S9 · Feinschliff

Ziel: Der Nutzer gibt die Probe-Mappe frei. Sie wird zum Stilbeispiel, nicht zur Textvorlage.

1. Frage (Mehrfachauswahl): Ton passt nicht · Aufbau/Bausteine passen nicht · Inhalt/Gewichtung passt nicht · Design passt nicht · Lebenslauf passt nicht · Alles passt. → `feedback_eingeholt`
2. Zu jedem gewählten Punkt eine kurze Nachfrage, die Änderung umsetzen und in der richtigen Datei speichern: Ton → `stil.md` · Aufbau, Einstieg, Softskill-Platzierung → `anschreiben-framework.md` (mit Eintrag im Änderungsprotokoll) · Design → `design.json` (neue Schriften mit `werkzeuge/schrift_laden.py` nach `fonts/`, nicht mehr benötigte nach `fonts/_alt/` verschieben) · Fakten → Pool (nach `pool-pflegen`) · Lebenslauf-Aufbau → `design.json` (Reihenfolge) bzw. `lebenslauf.md`. Die Probe-Mappe neu bauen und senden, dann zurück zu Punkt 1. Sind alle Änderungen gespeichert (oder war die Antwort sofort „Alles passt“): → `aenderungen_gespeichert`
3. Nur bei ausdrücklichem „Alles passt“ bzw. „freigegeben“: → `nutzer_freigabe`. Nach 3 Runden ohne Freigabe: den Rest mit `punkt S9 "…"` notieren und fragen, ob die aktuelle Fassung als Ausgangspunkt freigegeben wird.
4. Das freigegebene Probe-Anschreiben als `basis/anschreiben-referenz.md` speichern. Kopfnotiz, danach eine Zeile `---`, danach der Brief:
   „Stilbeispiel aus dem Probelauf. Übernehmen: Satzlänge, Ton, Dichte, Verhältnis Fakten zu Persönlichkeit. Nicht übernehmen: Sätze, Einstieg, Aufhänger, Reihenfolge der Belege. Die Firma ist fiktiv. Neue Anschreiben müssen `werkzeuge/aehnlichkeit.py` gegen diese Datei bestehen.“
   Zusätzlich im Kopf: Einstiegstyp und Formeln, die im Probebrief genutzt wurden. → `referenz_gespeichert`

Ende: `abschliessen S9`, direkt weiter mit S10.
