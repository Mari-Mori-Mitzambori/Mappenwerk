#!/usr/bin/env python3
"""Onboarding-Status prüfen und fortschreiben (einzige erlaubte Art, config/status.json zu ändern).

Aufruf (Pfad = config/status.json; statt python ggf. python3 bzw. py):
  python status.py <pfad> zeigen
  python status.py <pfad> start <Schritt>                     z. B. start S3
  python status.py <pfad> kriterium <Schritt> <Name> [uebersprungen]
  python status.py <pfad> punkt <Schritt> "<offener Punkt>"
  python status.py <pfad> abschliessen <Schritt>
  python status.py <pfad> zuruecksetzen <Schritt>              nur auf ausdrücklichen Wunsch des Nutzers
Exit-Code 0 = OK, 1 = STOPP (Meldung beachten, nicht weitermachen).
"""
import json
import os
import sys
from datetime import datetime


def jetzt():
    return datetime.now().isoformat(timespec="seconds")


def stopp(text):
    print(f"STOPP: {text}")
    sys.exit(1)


def laden(pfad):
    try:
        with open(pfad, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        stopp(f"{pfad} fehlt. Aus vorlagen/status-vorlage.json wiederherstellen.")
    except json.JSONDecodeError as e:
        stopp(f"{pfad} ist kein gültiges JSON ({e}). Nicht von Hand reparieren, Nutzer informieren.")


def speichern(pfad, daten):
    daten["zuletzt_geaendert"] = jetzt()
    tmp = pfad + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, pfad)  # atomar: nie eine halb geschriebene Datei


def finde(daten, sid):
    for i, s in enumerate(daten["schritte"]):
        if s["id"] == sid:
            return i, s
    stopp(f"unbekannter Schritt {sid}. Erlaubt: {', '.join(x['id'] for x in daten['schritte'])}")


def protokoll(daten, sid, text):
    daten["verlauf"].append({"zeit": jetzt(), "schritt": sid, "ereignis": text})


def offene(s):
    return [k for k, v in s["kriterien"].items() if v is False]


def vorherige_offen(daten, i):
    for vorher in daten["schritte"][:i]:
        if vorher["status"] != "erledigt":
            return vorher
    return None


def abhaengige(daten, sid):
    """sid plus alle direkt und indirekt abhängigen Schritte (wirkt_auf, transitiv)."""
    nach_id = {s["id"]: s for s in daten["schritte"]}
    ergebnis, stapel = set(), [sid]
    while stapel:
        x = stapel.pop()
        if x in ergebnis:
            continue
        ergebnis.add(x)
        stapel.extend(nach_id[x].get("wirkt_auf", []))
    return ergebnis


def zeigen(daten):
    n = len(daten["schritte"])
    print(f"Onboarding: {daten['onboarding']} · aktueller Schritt: {daten['aktueller_schritt'] or '–'}")
    for nr, s in enumerate(daten["schritte"], 1):
        zeile = f"{nr}/{n} {s['id']} {s['name']}: {s['status']}"
        if s["status"] != "erledigt" and offene(s):
            zeile += " · offen: " + ", ".join(offene(s))
        if s["offene_punkte"]:
            zeile += f" · Notizen: {len(s['offene_punkte'])}"
        print(zeile)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    pfad, befehl, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    daten = laden(pfad)

    if befehl == "zeigen":
        zeigen(daten)
        return
    if not args:
        stopp("Schritt fehlt")

    sid = args[0]
    i, s = finde(daten, sid)

    if befehl == "start":
        vorher = vorherige_offen(daten, i)
        if vorher:
            stopp(f"{vorher['id']} ({vorher['name']}) ist nicht erledigt. Erst diesen Schritt abschließen.")
        if s["status"] == "erledigt":
            weiter = daten["aktueller_schritt"] or "Regelbetrieb (Onboarding abgeschlossen)"
            stopp(f"{sid} ist bereits erledigt. Weiter mit {weiter}.")
        if s["status"] == "offen":
            s["status"] = "in_arbeit"
            s["begonnen"] = jetzt()
            protokoll(daten, sid, "gestartet")
        else:
            protokoll(daten, sid, "fortgesetzt")
        daten["onboarding"] = "in_arbeit"
        daten["aktueller_schritt"] = sid

    elif befehl == "kriterium":
        if len(args) < 2:
            stopp("Kriterium fehlt")
        if s["status"] != "in_arbeit":
            stopp(f"{sid} ist nicht in Arbeit (Status: {s['status']}). Erst 'start {sid}'.")
        name = args[1]
        if name not in s["kriterien"]:
            stopp(f"unbekanntes Kriterium {name} in {sid}. Erlaubt: {', '.join(s['kriterien'])}")
        wert = True
        if len(args) > 2:
            if args[2] != "uebersprungen":
                stopp(f"unbekannter Zusatz '{args[2]}'. Erlaubt ist nur 'uebersprungen'.")
            if name not in s.get("optional", []):
                stopp(f"{name} ist Pflicht und kann nicht übersprungen werden.")
            wert = "uebersprungen"
        s["kriterien"][name] = wert
        protokoll(daten, sid, f"{name} = {wert}")

    elif befehl == "punkt":
        if len(args) < 2:
            stopp("Text fehlt")
        s["offene_punkte"].append(args[1])
        protokoll(daten, sid, f"Notiz: {args[1]}")

    elif befehl == "abschliessen":
        if s["status"] != "in_arbeit":
            stopp(f"{sid} ist nicht in Arbeit (Status: {s['status']}).")
        if offene(s):
            stopp(f"{sid} kann nicht abgeschlossen werden. Offen: {', '.join(offene(s))}")
        s["status"] = "erledigt"
        s["abgeschlossen"] = jetzt()
        protokoll(daten, sid, "abgeschlossen")
        naechster = next((x for x in daten["schritte"] if x["status"] != "erledigt"), None)
        if naechster:
            daten["aktueller_schritt"] = naechster["id"]
        else:
            daten["onboarding"] = "abgeschlossen"
            daten["aktueller_schritt"] = None
            protokoll(daten, sid, "Onboarding abgeschlossen")

    elif befehl == "zuruecksetzen":
        vorher = vorherige_offen(daten, i)
        if vorher:
            stopp(f"{vorher['id']} ({vorher['name']}) ist noch offen. Zurücksetzen geht nur auf Schritte vor dem aktuellen.")
        if s["status"] == "offen":
            stopp(f"{sid} ist noch offen, Zurücksetzen nicht nötig. Weiter mit {daten['aktueller_schritt']}.")
        betroffen = abhaengige(daten, sid) | {daten["schritte"][-1]["id"]}
        for spaeter in daten["schritte"][i:]:
            if spaeter["id"] in betroffen:
                spaeter["kriterien"] = {k: False for k in spaeter["kriterien"]}
                spaeter["abgeschlossen"] = None
                if spaeter["id"] == sid:
                    spaeter["status"] = "in_arbeit"
                    spaeter["begonnen"] = jetzt()
                else:
                    spaeter["status"] = "offen"
                    spaeter["begonnen"] = None
        daten["onboarding"] = "in_arbeit"
        daten["aktueller_schritt"] = sid
        protokoll(daten, sid, "zurückgesetzt auf Wunsch des Nutzers; betroffen: "
                  + ", ".join(x["id"] for x in daten["schritte"] if x["id"] in betroffen))

    else:
        print(__doc__)
        sys.exit(1)

    speichern(pfad, daten)
    print(f"OK: {befehl} {' '.join(args)}")
    zeigen(daten)


if __name__ == "__main__":
    main()
