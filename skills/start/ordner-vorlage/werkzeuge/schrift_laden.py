#!/usr/bin/env python3
"""Freie Schriften (Google Fonts, Lizenz OFL/Apache/UFL) als statische TTF nach fonts/ laden.

Erst aufrufen, wenn der Nutzer ein Design gewählt hat (Onboarding S5) oder wenn
mappe-bauen eine Schrift aus basis/design.json in fonts/ nicht findet.

Aufruf:
  python werkzeuge/schrift_laden.py <zielordner> "<Familie>" <Gewicht> [<Gewicht> ...]
  python werkzeuge/schrift_laden.py fonts "Source Serif 4" 400 600 700
  python werkzeuge/schrift_laden.py --design basis/design.json fonts      (alle Schriften aus design.json)
  python werkzeuge/schrift_laden.py --pruefen "<Familie>"                   (nur prüfen, ob ladbar; lädt nichts)

Quelle: https://raw.githubusercontent.com/google/fonts/main/<lizenz>/<ordner>/
Variable Fonts werden mit fontTools auf feste Gewichte instanziiert (keine variablen
Fonts im PDF). Ergebnisdateien: <FamilieOhneLeerzeichen>-<Gewicht>.ttf (+ -Italic),
dazu LIZENZ_<Familie>.txt. Ausgabe pro Datei: OK <pfad> | FEHLER <grund>.
Exit-Code 0 = alles geladen, 1 = mindestens ein Fehler.
"""
import io
import json
import os
import re
import sys
import urllib.request

BASIS = "https://raw.githubusercontent.com/google/fonts/main"
LIZENZEN = ("ofl", "apache", "ufl")
LIZENZDATEIEN = ("OFL.txt", "LICENSE.txt", "UFL.txt")


def holen(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def finde_familie(familie):
    """Liefert (lizenz, ordner, metadata_text) oder None."""
    ordner = re.sub(r"[^a-z0-9]", "", familie.lower())
    for liz in LIZENZEN:
        try:
            meta = holen(f"{BASIS}/{liz}/{ordner}/METADATA.pb").decode("utf-8")
            return liz, ordner, meta
        except Exception:
            continue
    return None


def dateien_aus_metadata(meta):
    """Liste von dicts {datei, stil, gewicht} aus METADATA.pb."""
    eintraege = []
    for block in re.findall(r"fonts \{(.*?)\}", meta, flags=re.S):
        datei = re.search(r'filename: "([^"]+)"', block)
        stil = re.search(r'style: "([^"]+)"', block)
        gewicht = re.search(r"weight: (\d+)", block)
        if datei:
            eintraege.append({
                "datei": datei.group(1),
                "stil": stil.group(1) if stil else "normal",
                "gewicht": int(gewicht.group(1)) if gewicht else 400,
            })
    return eintraege


def achsen_aus_metadata(meta):
    achsen = {}
    for block in re.findall(r"axes \{(.*?)\}", meta, flags=re.S):
        tag = re.search(r'tag: "([^"]+)"', block)
        lo = re.search(r"min_value: ([\d.]+)", block)
        hi = re.search(r"max_value: ([\d.]+)", block)
        if tag and lo and hi:
            achsen[tag.group(1)] = (float(lo.group(1)), float(hi.group(1)))
    return achsen


def laden(zielordner, familie, gewichte, kursiv=False):
    from fontTools.ttLib import TTFont
    fehler = 0
    treffer = finde_familie(familie)
    if not treffer:
        print(f"FEHLER {familie}: nicht in Google Fonts gefunden (nur freie Schriften erlaubt; Alternative wählen)")
        return 1
    liz, ordner, meta = treffer
    eintraege = dateien_aus_metadata(meta)
    achsen = achsen_aus_metadata(meta)
    os.makedirs(zielordner, exist_ok=True)
    name = familie.replace(" ", "")
    stile = ["normal"] + (["italic"] if kursiv else [])
    for stil in stile:
        for g in gewichte:
            g = int(g)
            ziel = os.path.join(zielordner, f"{name}-{g}{'-Italic' if stil == 'italic' else ''}.ttf")
            statisch = [e for e in eintraege if e["stil"] == stil and e["gewicht"] == g and "[" not in e["datei"]]
            variabel = [e for e in eintraege if e["stil"] == stil and "[" in e["datei"]]
            try:
                if statisch:
                    daten = holen(f"{BASIS}/{liz}/{ordner}/{statisch[0]['datei']}")
                    with open(ziel, "wb") as f:
                        f.write(daten)
                elif variabel:
                    from fontTools.varLib import instancer
                    wght = achsen.get("wght")
                    if wght and not (wght[0] <= g <= wght[1]):
                        raise ValueError(f"Gewicht {g} nicht verfügbar (Bereich {wght[0]:.0f}–{wght[1]:.0f})")
                    font = TTFont(io.BytesIO(holen(f"{BASIS}/{liz}/{ordner}/{variabel[0]['datei']}")))
                    lage = {}
                    for tag, (lo, hi) in achsen.items():
                        if tag == "wght":
                            lage[tag] = g
                        elif tag == "ital":
                            lage[tag] = 1 if stil == "italic" else 0
                        else:
                            # alle übrigen Achsen (opsz, wdth, …) auf Standard festsetzen
                            standard = next((a.defaultValue for a in font["fvar"].axes if a.axisTag == tag), lo)
                            lage[tag] = standard
                    statisch_font = instancer.instantiateVariableFont(font, lage, updateFontNames=True)
                    statisch_font.save(ziel)
                else:
                    raise ValueError(f"kein Schnitt mit Gewicht {g} ({stil})")
                # Kontrolle: Datei ist eine statische TTF
                pruef = TTFont(ziel)
                if "fvar" in pruef:
                    raise ValueError("Ergebnis ist noch variabel")
                print(f"OK {ziel}")
            except Exception as e:
                fehler += 1
                print(f"FEHLER {familie} {g} {stil}: {e}")
    for lizdatei in LIZENZDATEIEN:
        try:
            with open(os.path.join(zielordner, f"LIZENZ_{name}.txt"), "wb") as f:
                f.write(holen(f"{BASIS}/{liz}/{ordner}/{lizdatei}"))
            break
        except Exception:
            continue
    return 1 if fehler else 0


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(1)
    if a[0] == "--pruefen":
        t = finde_familie(a[1])
        if not t:
            print(f"FEHLER {a[1]}: nicht gefunden")
            sys.exit(1)
        e = dateien_aus_metadata(t[2])
        w = achsen_aus_metadata(t[2]).get("wght")
        if any("[" in x["datei"] for x in e) and w:
            print(f"OK {a[1]} ({t[0]}/{t[1]}): variabel, Gewichte {w[0]:.0f}–{w[1]:.0f} frei wählbar"
                  + (", kursiv vorhanden" if any(x["stil"] == "italic" for x in e) else ""))
        else:
            print(f"OK {a[1]} ({t[0]}/{t[1]}): " + ", ".join(sorted({f"{x['gewicht']}{'i' if x['stil'] == 'italic' else ''}" for x in e})))
        return
    if a[0] == "--design":
        design = json.load(open(a[1], encoding="utf-8"))
        ziel = a[2] if len(a) > 2 else "fonts"
        rc = 0
        for rolle, s in design["schriften"].items():
            if not isinstance(s, dict) or "familie" not in s:
                continue
            rc |= laden(ziel, s["familie"], list(s["dateien"].keys()), kursiv=s.get("kursiv", False))
        sys.exit(rc)
    if len(a) < 3:
        print(__doc__)
        sys.exit(1)
    sys.exit(laden(a[0], a[1], a[2:]))


if __name__ == "__main__":
    main()
