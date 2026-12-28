#!/usr/bin/env python3
"""Suchmails aus dem Postfach lesen und Bewerbungsentwürfe bauen. Versendet nichts.

Aufruf (statt python3 ggf. py; Name und Adresse stehen in postfach/config.json, sonst --config angeben):
  python3 -I mail.py lesen <ordner mit .eml> <ausgabe.json>
      Je Mail: datei, von, betreff, datum, text (gekürzt), links [{text, url}], anhaenge (Namen).
  python3 -I mail.py entwurf --an <adresse> --betreff <text> --text <datei.txt> --pdf <mappe.pdf>
                             --anzeige <bewertung.md> --aus <ziel.eml> [--pdfname <name.pdf>]
      Baut den Entwurf als .eml. Bricht ab, wenn die Empfängeradresse nicht wörtlich in der
      gespeicherten Anzeige steht, das PDF fehlt oder im Text noch Platzhalter sind.
"""
import argparse
import html
import json
import re
import sys
from email import policy
from email.headerregistry import Address
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import format_datetime, make_msgid
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[2] / "postfach" / "config.json"
MAX_TEXT = 30000
# Diese Links lösen etwas aus oder führen nicht zu Stellen; sie werden nie ausgegeben.
SPERRE = re.compile(r"unsubscribe|abmeld|abbestell|optout|opt-out|confirm|bestaetig|bestätig|verify|verifizier|"
                    r"password|passwort|reset|login|logout|signin|delete|loesch|lösch|einstellungen|settings|preferences|"
                    r"privacy|datenschutz|impressum|facebook\.com|instagram\.com|twitter\.com|youtube\.com|"
                    r"apps\.apple\.com|play\.google\.com", re.I)


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.text, self.offen, self.stumm = [], [], None, 0

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script", "head"):
            self.stumm += 1
        elif tag == "a":
            self.offen = [dict(attrs).get("href") or "", []]
        elif tag in ("br", "p", "div", "tr", "li", "h1", "h2", "h3", "h4", "table"):
            self.text.append("\n")
        elif tag == "img" and self.offen:
            self.offen[1].append(dict(attrs).get("alt") or "")

    def handle_endtag(self, tag):
        if tag in ("style", "script", "head"):
            self.stumm = max(0, self.stumm - 1)
        elif tag == "a" and self.offen:
            self.links.append((" ".join("".join(self.offen[1]).split()), self.offen[0]))
            self.offen = None

    def handle_data(self, data):
        if self.stumm:
            return
        self.text.append(data)
        if self.offen:
            self.offen[1].append(data)


def sauber(t):
    t = re.sub(r"[\u200b-\u200f\u2060\ufeff\u00ad\u034f]", "", t)
    t = re.sub(r"[ \t\u00a0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def teil(m, art):
    p = m.get_body(preferencelist=(art,))
    if p is None:
        return ""
    try:
        return p.get_content()
    except (LookupError, UnicodeError):
        return (p.get_payload(decode=True) or b"").decode("utf-8", "replace")


def lies_mail(pfad):
    m = BytesParser(policy=policy.default).parsebytes(pfad.read_bytes())
    h, t = teil(m, "html"), teil(m, "plain")
    p = Links()
    p.feed(h)
    links = p.links or [("", html.unescape(u)) for u in re.findall(r"https?://[^\s<>\"')\]]+", t)]
    gesehen, liste = set(), []
    for txt, url in links:
        url = url.strip()
        if not url.lower().startswith("http") or url in gesehen or SPERRE.search(url) or SPERRE.search(txt):
            continue
        gesehen.add(url)
        liste.append({"text": txt[:200], "url": url})
    text = sauber("".join(p.text)) if h else sauber(t)
    return {"datei": pfad.name, "von": str(m.get("From", "")), "betreff": str(m.get("Subject", "")),
            "datum": str(m.get("Date", "")), "text": text[:MAX_TEXT], "text_gekuerzt": len(text) > MAX_TEXT,
            "links": liste, "anhaenge": [a.get_filename() or "ohne Namen" for a in m.iter_attachments()]}


def lesen(a):
    aus = []
    for f in sorted(Path(a.ordner).glob("*.eml")):
        try:
            aus.append(lies_mail(f))
        except Exception as e:  # eine kaputte Mail darf den Lauf nicht stoppen
            aus.append({"datei": f.name, "fehler": repr(e)})
    Path(a.ausgabe).write_text(json.dumps(aus, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {len(aus)} Mails, {sum(len(x.get('links', [])) for x in aus)} Links, "
          f"{sum('fehler' in x for x in aus)} nicht lesbar → {a.ausgabe}")


def stopp(t):
    print("STOPP: " + t)
    sys.exit(1)


def entwurf(a):
    try:
        konto = json.loads(Path(a.config).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        stopp(f"{a.config} fehlt. Postfach zuerst einrichten.")
    name, absender = (konto.get("name") or "").strip(), (konto.get("adresse") or "").strip()
    if not name or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", absender):
        stopp("In postfach/config.json fehlen „name“ oder „adresse“.")
    an = a.an.strip()
    if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+", an):
        stopp(f"„{an}“ ist keine einzelne gültige Adresse.")
    anzeige = Path(a.anzeige).read_text(encoding="utf-8").lower()
    if not re.search(r"(?<![a-z0-9._%+-])" + re.escape(an.lower()) + r"(?![a-z0-9-]|\.[a-z0-9])", anzeige):
        stopp(f"{an} steht nicht in der gespeicherten Anzeige.")
    text = Path(a.text).read_text(encoding="utf-8").strip()
    if not text or re.search(r"\[[^\]]*\]|\bxy\b|TODO|XXX", text):
        stopp("E-Mail-Text ist leer oder enthält Platzhalter.")
    pdf = Path(a.pdf)
    daten = pdf.read_bytes()
    if not daten.startswith(b"%PDF"):
        stopp("Anhang ist keine PDF.")
    if len(daten) > 10 * 1024 * 1024:
        stopp("Mappe ist größer als 10 MB.")
    m = EmailMessage(policy=policy.SMTP)
    m["From"] = Address(name, addr_spec=absender)
    m["To"] = an
    m["Subject"] = " ".join(a.betreff.split())
    m["Date"] = format_datetime(datetime.now(timezone.utc))
    m["Message-ID"] = make_msgid(domain=absender.split("@")[1])
    m.set_content(text + "\n")
    m.add_attachment(daten, maintype="application", subtype="pdf", filename=a.pdfname or pdf.name)
    Path(a.aus).write_bytes(m.as_bytes())
    print(f"OK: Entwurf an {an} mit {a.pdfname or pdf.name} ({len(daten) // 1024} KB) → {a.aus}")


p = argparse.ArgumentParser()
s = p.add_subparsers(required=True)
q = s.add_parser("lesen"); q.add_argument("ordner"); q.add_argument("ausgabe"); q.set_defaults(f=lesen)
q = s.add_parser("entwurf")
for n in ("an", "betreff", "text", "pdf", "anzeige", "aus"):
    q.add_argument("--" + n, required=True)
q.add_argument("--config", default=str(CONFIG))
q.add_argument("--pdfname", help="Dateiname, den der Empfänger sieht")
q.set_defaults(f=entwurf)
a = p.parse_args()
a.f(a)
