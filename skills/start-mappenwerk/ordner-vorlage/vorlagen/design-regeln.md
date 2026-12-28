# Design-Regeln (Grundlage für S5 und mappe-bauen)

Es gibt kein festes Grunddesign. Die drei Entwürfe in S5 sind drei Designrichtungen, hergeleitet aus einer Recherche zum Zielmarkt der Person und aus ihrer Persönlichkeit. Für alle Entwürfe gelten die festen Regeln unten. Innerhalb dieser Regeln ist der Spielraum bewusst groß.

## Feste Regeln (ATS und Lesbarkeit)
- A4, einspaltig. Mehrspaltige Vorlagen werden einspaltig umgesetzt: Seitenleisten-Inhalte (Kontakt, Kompetenzen, Sprachen) wandern als eigene Abschnitte in den Hauptfluss.
- Eine Label-Spalte (z. B. Zeitraum links neben der Station) ist erlaubt, wenn sie im HTML **vor** dem Inhalt der Zeile steht und als Text markierbar bleibt. Keine Tabellen für das Seitenlayout.
- Kontaktdaten im Seiteninhalt, nicht in Kopf- oder Fußzeilenbereichen (`@page`-Ränder). Die Folgeseiten-Kopfzeile ist nur eine Wiederholung.
- Übliche Abschnittsnamen: Profil · Kompetenzen · Berufserfahrung · Ausbildung · Zertifikate · Sprachen · Engagement, optional Tools (englisch: Summary · Skills · Experience · Education · Certifications · Languages · Volunteering, optional Tools).
- Keine Icons statt Text, keine Skill-Balken oder Sterne, keine Grafiken mit Text, keine Hintergrundbilder. Farbflächen nur dekorativ und ohne Text darauf.
- Ränder 0,5–0,75 in; Folgeseiten oben mind. 0,42 in.
- Fließtext 10–11,5 pt (nie unter 10 pt), Zeilenhöhe 1,35–1,5.
- Kontrast Text/Hintergrund mind. 7:1, Akzentfarbe auf Weiß mind. 4,5:1 (prüfen und notieren).
- Anschreiben genau 1 Seite, Lebenslauf höchstens 2 Seiten. Kopf in Anschreiben und Lebenslauf gleich (in der für die Stelle gewählten Kopfvariante).
- Höchstens 2 Schriftfamilien pro Entwurf (Text + Auszeichnung), höchstens 4 Schnitte insgesamt.

## Schriften
- Nur freie Schriften (Lizenz OFL, Apache oder UFL), weil sie in die PDF eingebettet und im Ordner gespeichert werden. Quelle: Google Fonts über `werkzeuge/schrift_laden.py`.
- Nur statische TTF. Variable Fonts instanziiert das Skript selbst auf feste Gewichte. Per `@font-face` mit fester `font-weight` einbinden.
- Liefert der Nutzer eine eigene Schriftdatei mit freier Lizenz, darf sie verwendet werden (nach `fonts/` kopieren, Lizenz dazulegen).
- **Vor der Designwahl** liegen keine Schriften in `fonts/`. Vorschauen nutzen `arbeit/_design/vorschau-fonts/` in der Arbeitsumgebung.

### Freie Entsprechungen für verbreitete nicht-freie Schriften
| Original | Frei (gleiche Laufweite) | Frei (ähnlicher Charakter) |
|---|---|---|
| Calibri | Carlito | Source Sans 3, Open Sans |
| Cambria | Caladea | Source Serif 4 |
| Arial, Helvetica | Arimo | Inter, Work Sans |
| Times New Roman | Tinos | Libre Baskerville, Crimson Pro |
| Georgia | Gelasio | Lora, Merriweather |
| Garamond | – | EB Garamond |
| Segoe UI | – | Open Sans, Source Sans 3 |
| Futura, Century Gothic | – | Jost |
| Avenir, Proxima Nova, Gotham | – | Manrope, Nunito Sans, Montserrat |

### Schriftwahl
Jede frei lizenzierte Schrift aus Google Fonts ist erlaubt. Gewählt wird nach dem Charakter der Designrichtung, nicht nach Gewohnheit. Die Liste unten ist eine **Orientierung** für Schriftcharaktere, keine Grenze.
- **Grotesk, sachlich-neutral:** IBM Plex Sans · Public Sans · Hanken Grotesk · Instrument Sans · Schibsted Grotesk
- **Grotesk, warm/humanistisch:** Source Sans 3 · Fira Sans · Atkinson Hyperlegible · Mulish · Nunito Sans
- **Grotesk, geometrisch/markant:** Jost · Outfit · Space Grotesk · Sora · Lexend
- **Grotesk, schmal/kompakt (für dichte Profile):** Archivo · Barlow · IBM Plex Sans Condensed · Roboto Condensed
- **Serif, klassisch/seriös:** Source Serif 4 · Libre Baskerville · EB Garamond · Crimson Pro · Cormorant Garamond (nur Überschriften)
- **Serif, zeitgenössisch/redaktionell:** Newsreader · Fraunces · Literata · Spectral · Young Serif (nur Überschriften)
- **Serif, lesefreundlich:** Lora · Merriweather · Gelasio · PT Serif
- **Slab/Charakter:** Roboto Slab · Zilla Slab · Bitter
- **Mono (nur Auszeichnungen wie Daten oder Tools):** IBM Plex Mono · JetBrains Mono · DM Mono
Regeln:
- **Gewohnheitsschriften** (Inter, Open Sans, Roboto, Lato, Montserrat, Arial-Ersatz Arimo) nur, wenn die Recherche genau diesen neutralen Charakter verlangt; die Begründung steht in der Herleitung der Richtung.
- Schriftpaare bewusst bauen: Kontrast über Klasse (z. B. Serif-Überschrift + Grotesk-Text) oder über Gewicht und Breite innerhalb einer Familie. Zwei ähnliche Grotesken nebeneinander vermeiden.
- Anzeigeschriften mit starkem Charakter nur für Name und Überschriften, nie für Fließtext.
- Vor der Verwendung mit `schrift_laden.py --pruefen "<Familie>"` prüfen, ob sie ladbar ist.

## Regeln für die drei Designrichtungen
- **Herleitung statt Vorlage:** Jede Richtung stützt sich auf mindestens zwei Befunde aus `arbeit/_design/markt-recherche.md` und mindestens ein Persönlichkeitsmerkmal aus dem Pool. Ohne Herleitung kein Entwurf.
- **Spielraum:** Alle drei liegen im Gestaltungsspielraum aus der Recherche (1–5): eine am zurückhaltenden Rand, eine in der Mitte, eine am mutigen Rand.
- **Vielfalt:** Jedes Paar unterscheidet sich in mindestens 5 von 7 Merkmalen:
  1. Schriftklasse des Fließtexts
  2. Schriftklasse der Überschriften
  3. Akzentfarbton (mind. 60° Farbtonabstand oder Wechsel zwischen farbig und neutral/dunkel)
  4. Farbmenge (neutral · akzentuiert · farbig, z. B. ein Farbband am Seitenrand ohne Text darauf)
  5. Überschriftenstil (Großbuchstaben mit Sperrung · Kapitälchen-Anmutung · Serif normal · in Akzentfarbe · mit/ohne Linie · mit Nummer oder Marke)
  6. Kopfanordnung (linksbündig · zentriert · Name groß mit Akzentlinie · Name und Kontakt in einer Zeile · Farbband über oder neben dem Kopf, ohne Text darauf)
  7. Dichte und Rhythmus (luftig mit viel Weißraum · ausgewogen · kompakt mit Label-Spalte)
- **Kein Standard ohne Grund:** Eine Richtung, die nur das Übliche wiederholt (serifenlos, Blau, linksbündig, dünne Linie), braucht eine ausdrückliche Begründung aus der Recherche.
- **Vorlage des Nutzers:** Höchstens eine Richtung darf eine Weiterentwicklung der Vorlage sein. Ist die Vorlage mehrspaltig, wird sie einspaltig.
- **Farbe:** aus Branche, Zielarbeitgebern und Persönlichkeit hergeleitet, Kontrast immer prüfen (siehe feste Regeln). Logos und Markenzeichen von Arbeitgebern werden nie übernommen.

## Schema `basis/design.json`
{
  "richtung": {"name": "z. B. Leise Präzision", "entwurf": "1 | 2 | 3 | Mischung", "leitidee": "ein Satz", "herleitung": ["Befund …", "Merkmal …"], "spielraum": 2, "recherche": "arbeit/_design/markt-recherche.md"},
  "herkunft": "z. B. Richtung 2, Akzent aus Mischung mit Richtung 1; Vorlage Lebenslauf_ATS.pdf nicht verwendet",
  "wireframe": "W1 | W2 | W3",
  "kopf": {"portal": "voll | kompakt | minimal", "email_druck": "voll | kompakt | minimal", "standard": "email_druck"},
  "reihenfolge": ["profil", "kompetenzen", "berufserfahrung", "ausbildung", "zertifikate", "sprachen", "engagement"],
  "profil_abschnitt": true,
  "schriften": {
    "text": {"familie": "Source Sans 3", "dateien": {"400": "SourceSans3-400.ttf", "600": "SourceSans3-600.ttf", "700": "SourceSans3-700.ttf"}},
    "auszeichnung": {"familie": "Source Serif 4", "dateien": {"600": "SourceSerif4-600.ttf"}},
    "ordner": "fonts/", "lizenz": "OFL"
  },
  "farben": {"text": "#1A1A1A", "akzent": "#1F5F7A", "sekundaer": "#5F6B73", "linien": "#D5DBDF"},
  "kontrast": {"text": "16.1:1", "akzent": "6.9:1"},
  "raender_in": {"oben": 0.55, "unten": 0.55, "seite": 0.6, "folgeseite_oben": 0.45},
  "groessen_pt": {"name": 20, "titelzeile": 11, "kontakt": 9, "ueberschrift": 10, "fliesstext": 10.5, "datum": 9, "kopfzeile_folgeseite": 8},
  "zeilenhoehe": 1.45,
  "absatzabstand_pt": 10,
  "ueberschrift_stil": {"schrift": "text | auszeichnung", "gewicht": 600, "grossbuchstaben": false, "sperrung_pt": 0, "linie_pt": 0, "farbe": "akzent"},
  "kopf_stil": {"ausrichtung": "links | zentriert", "akzentlinie": false, "farbband": "null | oben | links (dekorativ, ohne Text darauf)"},
  "dichte": "luftig | ausgewogen | kompakt",
  "foto": {"datei": "basis/unterlagen/… | null", "position": "oben rechts", "breite_cm": 3.4, "hoehe_cm": 4.4, "nur_lebenslauf": true},
  "label_spalte_cm": 3.6,
  "kopfzeile_folgeseite": "[Name] · Lebenslauf · Seite 2",
  "anpassungen": []
}
