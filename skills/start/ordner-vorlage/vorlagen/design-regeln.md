# Design-Regeln (Grundlage für S5 und mappe-bauen)

Es gibt kein festes Grunddesign. Entwurf A wird aus den Unterlagen des Nutzers abgeleitet, B und C sind bewusst andere Alternativen. Für alle Entwürfe gelten die festen Regeln unten.

## Feste Regeln (ATS und Lesbarkeit)
- A4, einspaltig. Mehrspaltige Vorlagen werden einspaltig umgesetzt: Seitenleisten-Inhalte (Kontakt, Kompetenzen, Sprachen) wandern als eigene Abschnitte in den Hauptfluss.
- Eine Label-Spalte (z. B. Zeitraum links neben der Station) ist erlaubt, wenn sie im HTML **vor** dem Inhalt der Zeile steht und als Text markierbar bleibt. Keine Tabellen für das Seitenlayout.
- Kontaktdaten im Seiteninhalt, nicht in Kopf- oder Fußzeilenbereichen (`@page`-Ränder). Die Folgeseiten-Kopfzeile ist nur eine Wiederholung.
- Übliche Abschnittsnamen: Profil · Kompetenzen · Berufserfahrung · Ausbildung · Zertifikate · Sprachen · Engagement (englisch: Summary · Skills · Experience · Education · Certifications · Languages · Volunteering).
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

### Schriftenpool für die Alternativen B und C
- **Sans, sachlich:** Inter · Source Sans 3 · IBM Plex Sans · Work Sans · Arimo
- **Sans, warm/rund:** Lato · Nunito Sans · Open Sans · Manrope
- **Sans, geometrisch:** Jost · Montserrat
- **Serif, klassisch:** Source Serif 4 · Libre Baskerville · EB Garamond · Crimson Pro
- **Serif, modern/lesefreundlich:** Lora · Merriweather · Gelasio
- **Mono (nur für Auszeichnungen):** IBM Plex Mono · JetBrains Mono
Vor der Verwendung mit `schrift_laden.py --pruefen "<Familie>"` prüfen, ob sie ladbar ist.

## Regeln für die drei Entwürfe
- **A „Aus deinen Unterlagen“:** übernimmt Farbwelt, Schriftklasse, Gewichtung und Details der Referenz (z. B. Linien, Großbuchstaben bei Überschriften). Ist die Referenz mehrspaltig, wird sie einspaltig. Gibt es keine Referenz: Charakter aus Zielrollen und Branchen ableiten.
- **B und C „Alternativen“:** unterscheiden sich von A in mindestens 3 von 4 Merkmalen:
  1. Schriftklasse oder -familie (mindestens eine der beiden Rollen in einer anderen Klasse)
  2. Akzentfarbton (Farbtonabstand mind. 60° oder Wechsel zwischen farbig und neutral/dunkel)
  3. Überschriftenstil (z. B. Großbuchstaben mit Sperrung · Kapitälchen-Anmutung · normal in Akzentfarbe · mit oder ohne Linie)
  4. Kopfanordnung innerhalb des Wireframes (linksbündig · zentriert · Name groß mit Akzentlinie)
  B und C unterscheiden sich auch voneinander in mindestens 2 dieser Merkmale. Faustregel: eine Alternative sachlicher, eine persönlicher als A.
- Farbvorschläge passend zu Branche und Persönlichkeit, Kontrast immer prüfen.

## Schema `basis/design.json`
{
  "entwurf": "A | B | C | Mischung",
  "herkunft": "z. B. A aus Lebenslauf_ATS.pdf (Calibri → Carlito, Akzent #1F5F7A)",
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
  "kopf_stil": {"ausrichtung": "links | zentriert", "akzentlinie": false},
  "foto": {"datei": "basis/unterlagen/… | null", "position": "oben rechts", "breite_cm": 3.4, "hoehe_cm": 4.4, "nur_lebenslauf": true},
  "label_spalte_cm": 3.6,
  "kopfzeile_folgeseite": "[Name] · Lebenslauf · Seite 2",
  "anpassungen": []
}
