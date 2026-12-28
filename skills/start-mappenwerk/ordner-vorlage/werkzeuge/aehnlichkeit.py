#!/usr/bin/env python3
"""Prüft, ob ein neues Anschreiben zu nah an Referenz oder früheren Anschreiben ist.

Aufruf (statt python ggf. python3 bzw. py):
  python werkzeuge/aehnlichkeit.py <neu.html|.md|.txt> [--framework basis/anschreiben-framework.md]
                                  [--vergleich <datei> ...] [--ordner arbeit] [--max 15]

Ohne --vergleich wird verglichen mit: basis/anschreiben-referenz.md und den letzten --max
Anschreiben unter <ordner>/*/anschreiben.html (ohne die geprüfte Datei).
Feste Sätze aus dem Framework (Abschnitt „Feste Sätze“, je Zeile „- „…““) sind erlaubt,
zählen aber gegen das Limit „feste Sätze pro Brief“ (Standard 1).

Grenzwerte (STOPP, wenn verletzt):
  - kein Satz mit ≥ 8 Wörtern wörtlich gleich (außer erlaubte feste Sätze)
  - keine gemeinsame Wortfolge mit ≥ 10 Wörtern
  - Ähnlichkeit (Wort-Dreiergruppen, Jaccard) zu jedem Vergleichstext ≤ 0,25
  - erster Satz nach der Anrede: die ersten 6 Wörter nicht gleich wie in einem der letzten 5 Briefe
Ausgabe: OK … | STOPP … (mit Fundstellen). Exit-Code 0 = OK, 1 = STOPP.
"""
import argparse
import glob
import html
import os
import re
import sys

# Grenzwerte (hier anpassbar)
SATZ_MIN_WOERTER = 8      # wörtlich gleiche Sätze ab dieser Länge sind verboten
FOLGE_WOERTER = 10        # gemeinsame Wortfolgen ab dieser Länge sind verboten
MAX_AEHNLICHKEIT = 0.25   # Jaccard-Ähnlichkeit der Wort-Dreiergruppen
EINSTIEG_WOERTER = 6      # so viele erste Wörter dürfen nicht gleich sein
EINSTIEG_BRIEFE = 5       # ... wie in den letzten N Briefen

ANREDE = re.compile(r"^(sehr geehrte|liebe|lieber|hallo|guten tag|dear|hi )", re.I)
GRUSS = re.compile(r"^(mit freundlichen grüßen|beste grüße|viele grüße|herzliche grüße|kind regards|best regards)", re.I)


def text_aus(pfad):
    roh = open(pfad, encoding="utf-8").read()
    if pfad.endswith(".html"):
        roh = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", roh, flags=re.S | re.I)
        roh = re.sub(r"<br\s*/?>|</p>|</div>|</h\d>", "\n", roh, flags=re.I)
        roh = html.unescape(re.sub(r"<[^>]+>", " ", roh))
    if pfad.endswith(".md") and "\n---" in roh:
        roh = roh.split("\n---", 1)[1]  # Kopfnotiz der Referenz weglassen
    return roh


def brieftext(roh):
    """Nur Fließtext zwischen Anrede und Gruß."""
    zeilen = [z.strip() for z in roh.splitlines() if z.strip()]
    start = next((i for i, z in enumerate(zeilen) if ANREDE.match(z)), -1) + 1
    ende = next((i for i, z in enumerate(zeilen) if GRUSS.match(z)), len(zeilen))
    return " ".join(zeilen[start:ende]) if start < ende else " ".join(zeilen)


def saetze(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]


def woerter(t):
    return re.findall(r"[\wäöüÄÖÜß%€-]+", t.lower())


def ngramme(w, n):
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def feste_saetze(framework):
    if not framework or not os.path.exists(framework):
        return set(), 1
    t = open(framework, encoding="utf-8").read()
    limit = re.search(r"feste Sätze pro Brief:\s*(\d+)", t)
    block = re.search(r"## Feste Sätze(.*?)(\n## |\Z)", t, flags=re.S)
    saetze_ = set()
    if block:
        for z in re.findall(r"„([^“]+)“", block.group(1)):
            saetze_.add(" ".join(woerter(z)))
    return saetze_, int(limit.group(1)) if limit else 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("neu")
    p.add_argument("--framework", default="basis/anschreiben-framework.md")
    p.add_argument("--vergleich", nargs="*")
    p.add_argument("--ordner", default="arbeit")
    p.add_argument("--max", type=int, default=15)
    a = p.parse_args()

    neu = brieftext(text_aus(a.neu))
    fest, limit = feste_saetze(a.framework)
    if a.vergleich:
        andere = a.vergleich
    else:
        andere = [x for x in ["basis/anschreiben-referenz.md"] if os.path.exists(x)]
        frueher = sorted(glob.glob(os.path.join(a.ordner, "*", "anschreiben.html")), key=os.path.getmtime, reverse=True)
        andere += [x for x in frueher if os.path.abspath(x) != os.path.abspath(a.neu)][: a.max]

    probleme = []
    neu_saetze = saetze(neu)
    benutzt_fest = [s for s in neu_saetze if " ".join(woerter(s)) in fest]
    if len(benutzt_fest) > limit:
        probleme.append(f"{len(benutzt_fest)} feste Sätze benutzt, erlaubt {limit}")
    # Feste Sätze vor Wortfolgen- und Ähnlichkeitsvergleich herausnehmen (sonst zählen
    # Wortfolgen über zwei aufeinanderfolgende feste Sätze hinweg als Treffer; Fix 08.12.2026)
    def ohne_feste(t_):
        return " ".join(s for s in saetze(t_) if " ".join(woerter(s)) not in fest)
    wn = woerter(ohne_feste(neu))
    erster = " ".join(wn[:EINSTIEG_WOERTER])
    for nr, pfad in enumerate(andere):
        alt = brieftext(text_aus(pfad))
        wa = woerter(ohne_feste(alt))
        alt_saetze = {" ".join(woerter(s)) for s in saetze(alt)}
        for s in neu_saetze:
            ns = " ".join(woerter(s))
            if len(ns.split()) >= SATZ_MIN_WOERTER and ns in alt_saetze and ns not in fest:
                probleme.append(f"Satz wörtlich aus {pfad}: „{s[:90]}…“")
        gemein = ngramme(wn, FOLGE_WOERTER) & ngramme(wa, FOLGE_WOERTER)
        gemein = {g for g in gemein if not any(" ".join(g) in f for f in fest)}
        if gemein:
            probleme.append(f"{len(gemein)} Wortfolgen ≥ {FOLGE_WOERTER} Wörter gleich mit {pfad}, z. B. „{' '.join(sorted(gemein)[0])}“")
        a3, b3 = ngramme(wn, 3), ngramme(wa, 3)
        j = len(a3 & b3) / max(1, len(a3 | b3))
        if j > MAX_AEHNLICHKEIT:
            probleme.append(f"Ähnlichkeit {j:.2f} zu {pfad} (erlaubt ≤ {MAX_AEHNLICHKEIT})")
        if nr <= EINSTIEG_BRIEFE and pfad.endswith("anschreiben.html") and erster and erster == " ".join(wa[:EINSTIEG_WOERTER]):
            probleme.append(f"gleicher Einstieg wie {pfad}: „{erster}“")

    if probleme:
        print("STOPP: Anschreiben zu nah an Vorhandenem. Umschreiben (andere Formulierung, anderer Aufhänger), dann erneut prüfen.")
        for x in dict.fromkeys(probleme):
            print(" -", x)
        sys.exit(1)
    print(f"OK: verglichen mit {len(andere)} Texten · feste Sätze {len(benutzt_fest)}/{limit}")


if __name__ == "__main__":
    main()
