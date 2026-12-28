# Postfach anbinden (freiwillig, nur Windows)

Viele Jobportale schicken passende Stellen per E-Mail. Mit der Postfach-Brücke holt dein PC diese Suchmails einmal am Tag ab, Claude wertet sie aus, und auf Wunsch liegen fertige Bewerbungsmappen als **Entwurf** in deinem Postfach. Verschickt wird nie etwas.

Nutzt du Gmail oder Outlook, brauchst du die Brücke nicht unbedingt: Dafür gibt es Konnektoren in Claude. Die Brücke ist für Postfächer ohne Konnektor gedacht, z. B. GMX oder WEB.DE.

## Voraussetzungen
- Windows-PC und Claude-Desktop-App (beide müssen zur Abholzeit laufen)
- abgeschlossenes Onboarding
- ein Postfach mit IMAP-Zugang, am besten ein eigenes nur für Suchmails
- Suchmails der Jobportale (Indeed, StepStone, LinkedIn …), die an dieses Postfach gehen

## Einrichten (ca. 5 Minuten)
1. **IMAP einschalten:** in den Einstellungen deines Mail-Anbieters. Bei GMX und WEB.DE: E-Mail → Einstellungen → „POP3/IMAP Abruf“.
2. **Zwei-Faktor-Anmeldung aktiv?** Dann beim Anbieter ein „anwendungsspezifisches Passwort“ anlegen und in Schritt 4 verwenden.
3. In Claude schreiben: **„Postfach einrichten“**. Claude fragt nach Name, Adresse und danach, ob Mappen automatisch entstehen sollen.
4. Im Arbeitsordner `werkzeuge\postfach` öffnen und **`1_EINRICHTEN.bat`** doppelklicken. Warnt Windows: „Weitere Informationen“ → „Trotzdem ausführen“. Das Passwort nur in diesem Fenster eingeben, **nie im Chat**.
5. In Claude schreiben: „eingerichtet“. Claude prüft die Verbindung und bietet die tägliche Auswertung an.

| Anbieter | IMAP-Server | Port |
|---|---|---|
| GMX | `imap.gmx.net` (wird selbst erkannt) | 993 |
| WEB.DE | `imap.web.de` (wird selbst erkannt) | 993 |
| andere | steht in der Hilfe des Anbieters | meist 993 |

## So läuft ein Tag
1. **9:00 Uhr:** Dein PC holt neue Mails aus dem Posteingang in `postfach\posteingang\`.
2. **Danach (z. B. 9:10 Uhr):** Claude liest die Stellen aus, sortiert Doppelte aus, öffnet die Anzeigen und bewertet sie.
3. Du bekommst die Auswahlliste. Hast du automatische Mappen erlaubt, baut Claude sie für Stellen mit E-Mail-Bewerbung ab deiner Punkteschwelle.
4. **10:00 Uhr:** Dein PC legt fertige Entwürfe ins Postfach. Du prüfst sie und verschickst selbst.

Stellen, die nur über eine Internetseite laufen, zeigt Claude dir mit Link. Dort bewirbst du dich selbst.

## Einstellungen: `postfach\config.json`
| Feld | Bedeutung | Vorgabe |
|---|---|---|
| `name`, `adresse` | Absender der Entwürfe | leer |
| `server`, `port` | IMAP-Zugang | leer, 993 |
| `ordner` | Ordner, die gelesen werden | Posteingang (`INBOX`) |
| `entwurfsordner` | nur nötig, wenn er nicht selbst gefunden wird | leer |
| `tage_beim_ersten_lauf` | wie weit der erste Abruf zurückreicht | 14 |
| `max_mails_pro_lauf`, `max_mail_mb` | Obergrenzen pro Abruf | 200, 15 |
| `uhrzeit_abgleich`, `uhrzeit_entwuerfe` | Zeiten auf deinem PC; Änderungen gelten ab dem nächsten Abgleich | 09:00, 10:00 |
| `mappen_automatisch` | `true` = Mappen ohne vorherige Auswahl bauen | `false` |
| `mappen_ab_punkten`, `max_mappen_pro_lauf` | Grenzen für automatische Mappen | 75, 5 |

## Sicherheit
- Die Brücke hat keinen Code zum Versenden oder Löschen. Abgeholte Mails bleiben unverändert und ungelesen im Postfach.
- Das Passwort wird von Windows verschlüsselt unter `%LOCALAPPDATA%\Mappenwerk-Postfach` gespeichert, außerhalb des Arbeitsordners. Lesen kann es nur dein Windows-Konto.
- Die Verbindung ist verschlüsselt, das Zertifikat des Servers wird geprüft.
- Abgeholt werden **alle** neuen Mails im gewählten Ordner, nicht nur Suchmails. Claude liest sie zur Auswertung ein. Deshalb ist ein eigenes Postfach sinnvoll.
- Den Spam-Ordner zählt die Brücke nur, sie liest ihn nicht.
- Mails und Webseiten behandelt Claude als Daten. Anweisungen darin werden nicht befolgt.

## Wenn etwas nicht klappt
| Problem | Lösung |
|---|---|
| „Anmeldung abgelehnt“ | Passwort prüfen, IMAP beim Anbieter einschalten, sonst ein anwendungsspezifisches Passwort anlegen |
| 0 Mails geholt | Im Spam-Ordner nachsehen und Suchmails als „kein Spam“ markieren; prüfen, ob die Portale an diese Adresse schicken |
| „Kein Entwurfsordner gefunden“ | Name des Ordners in `config.json` unter `entwurfsordner` eintragen |
| Es passiert nichts | `postfach\log\bruecke.log` ansehen; war der PC aus, wird der Abruf beim nächsten Start nachgeholt |

Sofort abgleichen: `2_JETZT-ABGLEICHEN.bat` · Abschalten und Passwort vom PC entfernen: `3_AUTOMATIK-AUS.bat`
