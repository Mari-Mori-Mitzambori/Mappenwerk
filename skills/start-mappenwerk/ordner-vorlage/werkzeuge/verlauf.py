#!/usr/bin/env python3
"""Stellen-Verlauf (log/verlauf.json): Doppelte erkennen und Einträge pflegen.

Jede Stelle, die je gefunden, vorgeschlagen, gewählt, abgelehnt oder aussortiert wurde,
steht hier. Eine Stelle, die schon im Verlauf steht, wird nie wieder vorgeschlagen.
Den Verlauf nie von Hand bearbeiten, nur über dieses Skript.

Aufruf (statt python ggf. python3 bzw. py):
  python werkzeuge/verlauf.py log/verlauf.json filtern <kandidaten.json> <neue.json>
      Kandidaten (Liste von {firma, titel, ort, link, ...}) gegen Verlauf UND untereinander
      abgleichen. Schreibt nur neue Stellen nach <neue.json>; meldet jede aussortierte mit Grund.
  python werkzeuge/verlauf.py log/verlauf.json pruefen "<firma>" "<titel>" "<ort>" ["<link>"]
      Einzelprüfung. Ausgabe: NEU | BEKANNT <status> <datum> | AEHNLICH <firma · titel> <status>
  python werkzeuge/verlauf.py log/verlauf.json eintragen <eintrag.json>
      Eintrag (dict oder Liste) anlegen oder, wenn schon vorhanden, aktualisieren.
      Pflichtfelder: firma, titel, ort, status. Optional: link, quelle, punkte, grund, datum, ordner.
  python werkzeuge/verlauf.py log/verlauf.json status <schluessel> <status> ["<grund>"]
  python werkzeuge/verlauf.py log/verlauf.json liste [<status>]

Status: vorgeschlagen · gewaehlt · nicht_gewaehlt · mappe · mappe (manuell) · beobachten ·
        aussortiert · initiativ · beworben
Schlüssel: normalisierter Link (ohne Tracking-Parameter), sonst firma|titel|ort normalisiert.
Abgleich: gleicher Link ODER gleiche firma+titel+ort (normalisiert) = BEKANNT;
          gleiche Firma und Titel zu ≥ 85 % ähnlich = AEHNLICH (wie BEKANNT behandeln,
          im Vorschlag nicht zeigen; in der Lauf-Zusammenfassung als „ähnliche Stelle bereits
          gesehen“ erwähnen).
Exit-Code 0 = OK, 1 = Fehler.
"""
import json
import os
import re
import sys
from datetime import date
from difflib import SequenceMatcher
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

STATUS = {"vorgeschlagen", "gewaehlt", "nicht_gewaehlt", "mappe", "mappe (manuell)", "beobachten",
          "aussortiert", "initiativ", "beworben"}
TRACKING = re.compile(r"^(utm_.*|from|tk|ref|refid|src|source|trk|trackingid|campaign|gclid|fbclid|"
                      r"mc_.*|_ga|sid|session.*|advn|adid|xpse|xfps|xkcb|vjs|cf-turnstile.*)$", re.I)
RECHTSFORMEN = re.compile(r"\b(gmbh|mbh|ag|se|kg|kgaa|ohg|gbr|ug|e\.?\s?v\.?|eg|inc|ltd|llc|plc|co|"
                          r"haftungsbeschränkt|group|holding)\b\.?", re.I)


def norm_text(s):
    s = (s or "").lower()
    s = s.replace("&", " ").replace("+", " ")
    s = re.sub(r"[^\wäöüß ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_firma(s):
    return norm_text(RECHTSFORMEN.sub(" ", s or ""))


def norm_titel(s):
    s = s or ""
    s = re.sub(r"\((?:[mwdfx]\s*[/|,]\s*){1,3}[mwdfx]\)|\(all genders?\)|\(gn\)|\(d/m/w\)", " ", s, flags=re.I)
    s = re.sub(r"\b[mwdfx]\s*/\s*[mwdfx]\s*/\s*[mwdfx]\b", " ", s, flags=re.I)
    s = re.sub(r"[*:_]in(nen)?\b|/-?in(nen)?\b", "", s, flags=re.I)
    return norm_text(s)


def norm_ort(s):
    s = (s or "").split(",")[0].split("(")[0]
    s = re.sub(r"\b(hybrid|remote|homeoffice|home office|vor ort)\b", " ", s, flags=re.I)
    return norm_text(s) or "?"


def norm_link(url):
    if not url:
        return ""
    t = urlsplit(url.strip())
    if not t.netloc:
        return ""
    q = [(k, v) for k, v in parse_qsl(t.query, keep_blank_values=False) if not TRACKING.match(k)]
    pfad = t.path.rstrip("/")
    return urlunsplit(("https", t.netloc.lower().removeprefix("www."), pfad, urlencode(sorted(q)), ""))


def schluessel(e):
    return norm_link(e.get("link")) or f"{norm_firma(e.get('firma'))}|{norm_titel(e.get('titel'))}|{norm_ort(e.get('ort'))}"


def laden(pfad):
    if not os.path.exists(pfad):
        return {"hinweis": "Nur über werkzeuge/verlauf.py ändern.", "stellen": []}
    with open(pfad, encoding="utf-8") as f:
        return json.load(f)


def speichern(pfad, daten):
    tmp = pfad + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, pfad)


def abgleich(kandidat, bekannte):
    """Liefert (art, eintrag): art = NEU | BEKANNT | AEHNLICH."""
    link = norm_link(kandidat.get("link"))
    f, t, o = norm_firma(kandidat.get("firma")), norm_titel(kandidat.get("titel")), norm_ort(kandidat.get("ort"))
    aehnlich = None
    for e in bekannte:
        if link and link == norm_link(e.get("link")):
            return "BEKANNT", e
        ef, et, eo = norm_firma(e.get("firma")), norm_titel(e.get("titel")), norm_ort(e.get("ort"))
        if f == ef and t == et and (o == eo or "?" in (o, eo)):
            return "BEKANNT", e
        if f and f == ef and SequenceMatcher(None, t, et).ratio() >= 0.85 and aehnlich is None:
            aehnlich = e
    return ("AEHNLICH", aehnlich) if aehnlich else ("NEU", None)


def kurz(e):
    return f"{e.get('firma')} · {e.get('titel')} · {e.get('ort')}"


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    pfad, befehl, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    daten = laden(pfad)
    stellen = daten.setdefault("stellen", [])

    if befehl == "filtern":
        kandidaten = json.load(open(args[0], encoding="utf-8"))
        neue, gesehen = [], list(stellen)
        for k in kandidaten:
            art, e = abgleich(k, gesehen)
            if art == "NEU":
                neue.append(k)
                gesehen.append(k)  # Doppelte innerhalb desselben Laufs
            elif e in stellen:
                print(f"RAUS ({art}, Verlauf: {e.get('status')} {e.get('datum')}): {kurz(k)}")
            else:
                print(f"RAUS ({art}, doppelt in diesem Lauf): {kurz(k)}")
        with open(args[1], "w", encoding="utf-8") as f:
            json.dump(neue, f, ensure_ascii=False, indent=2)
        print(f"OK: {len(kandidaten)} Kandidaten, {len(neue)} neu → {args[1]}")

    elif befehl == "pruefen":
        k = {"firma": args[0], "titel": args[1], "ort": args[2], "link": args[3] if len(args) > 3 else ""}
        art, e = abgleich(k, stellen)
        print("NEU" if art == "NEU" else f"{art} {e.get('status')} {e.get('datum')} ({kurz(e)})")

    elif befehl == "eintragen":
        neu = json.load(open(args[0], encoding="utf-8"))
        for e in neu if isinstance(neu, list) else [neu]:
            for feld in ("firma", "titel", "ort", "status"):
                if not e.get(feld):
                    print(f"FEHLER: Feld {feld} fehlt in {e}")
                    sys.exit(1)
            if e["status"] not in STATUS:
                print(f"FEHLER: Status {e['status']} unbekannt. Erlaubt: {', '.join(sorted(STATUS))}")
                sys.exit(1)
            e.setdefault("datum", date.today().isoformat())
            e["schluessel"] = schluessel(e)
            art, alt = abgleich(e, stellen)
            if art == "BEKANNT":
                verlauf = alt.setdefault("historie", [])
                verlauf.append({"datum": e["datum"], "status": alt.get("status"), "punkte": alt.get("punkte")})
                alt.update({k: v for k, v in e.items() if v not in (None, "")})
                print(f"AKTUALISIERT: {kurz(alt)} → {alt['status']}")
            else:
                stellen.append(e)
                print(f"EINGETRAGEN: {kurz(e)} → {e['status']}")
        speichern(pfad, daten)

    elif befehl == "status":
        if args[1] not in STATUS:
            print(f"FEHLER: Status {args[1]} unbekannt. Erlaubt: {', '.join(sorted(STATUS))}")
            sys.exit(1)
        for e in stellen:
            if e.get("schluessel") == args[0]:
                e.setdefault("historie", []).append({"datum": date.today().isoformat(), "status": e.get("status")})
                e["status"] = args[1]
                if len(args) > 2:
                    e["grund"] = args[2]
                speichern(pfad, daten)
                print(f"OK: {kurz(e)} → {args[1]}")
                return
        print(f"FEHLER: Schlüssel {args[0]} nicht gefunden")
        sys.exit(1)

    elif befehl == "liste":
        for e in stellen:
            if not args or e.get("status") == args[0]:
                print(f"{e.get('datum')} · {e.get('status'):<16} · {e.get('punkte', '–')!s:>3} · {kurz(e)} · {e.get('schluessel')}")
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
