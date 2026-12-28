<#
Postfach-Bruecke fuer Mappenwerk (nur Windows)
- holt neue Mails als .eml nach posteingang\ (nur lesend, Mails bleiben im Postfach ungelesen und unveraendert)
- legt fertige .eml aus entwuerfe\ausgang\ im Entwurfsordner des Postfachs ab
- kann nichts versenden und nichts loeschen: es gibt keinen Code fuer SMTP, STORE, MOVE oder EXPUNGE
Das Passwort liegt nur auf diesem PC, von Windows verschluesselt (DPAPI), ausserhalb des Mappenwerk-Ordners.
Aufruf: -Modus einrichten | abgleich | ablegen | automatik-aus
#>
param([ValidateSet('einrichten','abgleich','ablegen','automatik-aus')][string]$Modus = 'abgleich')

$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { Write-Host 'Die Postfach-Bruecke laeuft nur unter Windows.'; exit 1 }
# Dieses Skript liegt in werkzeuge\postfach\ und wird bei Updates ersetzt. Die Daten liegen in postfach\.
$Wurzel   = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Basis    = Join-Path $Wurzel 'postfach'
$ConfigDatei = Join-Path $Basis 'config.json'
if (-not (Test-Path -LiteralPath $ConfigDatei)) {
    [void](New-Item -ItemType Directory -Force -Path $Basis)
    Copy-Item -LiteralPath (Join-Path (Join-Path $Wurzel 'vorlagen') 'postfach-vorlage.json') -Destination $ConfigDatei
}
$Config   = [IO.File]::ReadAllText($ConfigDatei) | ConvertFrom-Json
$Lokal    = Join-Path $env:LOCALAPPDATA 'Mappenwerk-Postfach'
$Zugang   = Join-Path $Lokal 'zugang.xml'
$Zustand  = Join-Path $Lokal 'zustand.json'
$Eingang  = Join-Path $Basis 'posteingang'
$Ausgang  = Join-Path (Join-Path $Basis 'entwuerfe') 'ausgang'
$Abgelegt = Join-Path (Join-Path $Basis 'entwuerfe') 'abgelegt'
$LogDatei = Join-Path (Join-Path $Basis 'log') 'bruecke.log'
$Aufgabe  = 'Mappenwerk Postfach-Abgleich'
$Aufgabe2 = 'Mappenwerk Postfach-Entwuerfe'
$Latin1   = [Text.Encoding]::GetEncoding(28591)
$Utf8     = New-Object Text.UTF8Encoding($false)
$script:Nr = 0

function Melde([string]$Text) {
    $z = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss') + '  ' + $Text
    Write-Host $z
    [IO.File]::AppendAllText($LogDatei, $z + "`r`n", $Utf8)
}

# ---------- IMAP ----------
function Verbinde {
    $script:Tcp = New-Object Net.Sockets.TcpClient
    $script:Tcp.ReceiveTimeout = 60000
    $script:Tcp.SendTimeout = 60000
    $script:Tcp.Connect([string]$Config.server, [int]$Config.port)
    $ssl = New-Object Net.Security.SslStream($script:Tcp.GetStream(), $false)
    # Zertifikat wird von Windows geprueft; bei ungueltigem Zertifikat bricht die Verbindung ab
    $ssl.AuthenticateAsClient([string]$Config.server, $null, [Security.Authentication.SslProtocols]::Tls12, $true)
    $script:Netz = New-Object IO.BufferedStream($ssl, 65536)
    $g = LiesZeile
    if (-not $g.StartsWith('* OK')) { throw "Server antwortet unerwartet: $g" }
}
function LiesZeile {
    $ms = New-Object IO.MemoryStream
    while ($true) {
        $b = $script:Netz.ReadByte()
        if ($b -lt 0) { throw 'Verbindung vom Server getrennt' }
        if ($b -eq 10) { break }
        if ($b -ne 13) { $ms.WriteByte([byte]$b) }
    }
    return $Latin1.GetString($ms.ToArray())
}
function LiesBytes([int]$Anzahl) {
    $puffer = New-Object byte[] $Anzahl
    $pos = 0
    while ($pos -lt $Anzahl) {
        $n = $script:Netz.Read($puffer, $pos, $Anzahl - $pos)
        if ($n -le 0) { throw 'Verbindung beim Lesen abgebrochen' }
        $pos += $n
    }
    return ,$puffer
}
function Schreibe([byte[]]$Bytes) { $script:Netz.Write($Bytes, 0, $Bytes.Length); $script:Netz.Flush() }

# Teile: String = woertlich, byte[] = Literal
function Befehl([object[]]$Teile, [string]$Anzeige) {
    $script:Nr++
    $tag = 'M' + $script:Nr
    $zeilen = New-Object Collections.ArrayList
    $literale = New-Object Collections.ArrayList
    $text = $tag + ' '
    foreach ($t in $Teile) {
        if ($t -is [byte[]]) {
            Schreibe ($Latin1.GetBytes($text + '{' + $t.Length + "}`r`n"))
            while ($true) {
                $z = LiesZeile
                if ($z.StartsWith('+')) { break }
                if ($z.StartsWith($tag + ' ')) { throw "$Anzeige abgelehnt: $($z.Substring($tag.Length + 1))" }
            }
            Schreibe $t
            $text = ''
        } else { $text += [string]$t }
    }
    Schreibe ($Latin1.GetBytes($text + "`r`n"))
    while ($true) {
        $z = LiesZeile
        if ($z.StartsWith($tag + ' ')) {
            $rest = $z.Substring($tag.Length + 1)
            if (-not $rest.StartsWith('OK')) { throw "$Anzeige abgelehnt: $rest" }
            break
        }
        while ($z -match '\{(\d+)\}$') {
            [void]$literale.Add((LiesBytes ([int]$Matches[1])))
            $z += LiesZeile
        }
        [void]$zeilen.Add($z)
    }
    return @{ Zeilen = $zeilen; Literale = $literale }
}
function Zitat([string]$s) { return '"' + $s.Replace('\', '\\').Replace('"', '\"') + '"' }
function Argument([string]$s) {
    if ($s -match '^[\x20-\x7e]*$') { return (Zitat $s) }
    return ,([byte[]]$Utf8.GetBytes($s))
}
function Anmelden([Management.Automation.PSCredential]$Cred) {
    $pw = $Cred.GetNetworkCredential().Password
    $teile = New-Object Collections.ArrayList
    [void]$teile.Add('LOGIN '); [void]$teile.Add((Argument $Cred.UserName))
    [void]$teile.Add(' ');      [void]$teile.Add((Argument $pw))
    [void](Befehl $teile.ToArray() 'Anmeldung')
}
function Abmelden {
    try { [void](Befehl @('LOGOUT') 'Abmelden') } catch { }
    if ($script:Tcp) { $script:Tcp.Close() }
}
# IMAP-Ordnernamen (modifiziertes UTF-7) lesbar machen
function OrdnerKlartext([string]$s) {
    return [regex]::Replace($s, '&([^-]*)-', {
        param($m)
        $b = $m.Groups[1].Value
        if ($b -eq '') { return '&' }
        $b = $b.Replace(',', '/')
        while ($b.Length % 4) { $b += '=' }
        return [Text.Encoding]::BigEndianUnicode.GetString([Convert]::FromBase64String($b))
    })
}
function OrdnerListe {
    $r = Befehl @('LIST "" "*"') 'Ordnerliste'
    $liste = @()
    for ($i = 0; $i -lt $r.Zeilen.Count; $i++) {
        $z = [string]$r.Zeilen[$i]
        if ($z -match '^\* LIST \(([^)]*)\) (?:"[^"]*"|NIL) (.+)$') {
            $flags = $Matches[1]; $roh = $Matches[2]
            if ($roh -match '^"(.*)"$') { $roh = $Matches[1].Replace('\"', '"').Replace('\\', '\') }
            $liste += [pscustomobject]@{ Roh = $roh; Name = (OrdnerKlartext $roh); Flags = $flags }
        }
    }
    return $liste
}
function Entwurfsordner($Liste) {
    if ($Config.entwurfsordner) {
        $t = @($Liste | Where-Object { $_.Name -eq $Config.entwurfsordner })
        if ($t.Count) { return $t[0] }
    }
    $t = @($Liste | Where-Object { $_.Flags -match '\\Drafts' })
    if ($t.Count) { return $t[0] }
    $namen = @(('Entw' + [char]0xFC + 'rfe'), 'Drafts', 'Entwurf')
    $t = @($Liste | Where-Object { $namen -contains $_.Name })
    if ($t.Count) { return $t[0] }
    throw 'Kein Entwurfsordner gefunden. Bitte in config.json unter "entwurfsordner" eintragen.'
}

# ---------- Zustand ----------
function LadeZustand {
    $h = @{}
    if (Test-Path $Zustand) {
        $j = [IO.File]::ReadAllText($Zustand) | ConvertFrom-Json
        foreach ($p in $j.PSObject.Properties) { $h[$p.Name] = [string]$p.Value }
    }
    return $h
}
function SpeichereZustand($h) {
    $o = New-Object PSObject
    foreach ($k in $h.Keys) { $o | Add-Member -NotePropertyName $k -NotePropertyValue ([string]$h[$k]) }
    [IO.File]::WriteAllText($Zustand, ($o | ConvertTo-Json), $Utf8)
}
function SucheUids([string]$Kriterium) {
    $r = Befehl @("UID SEARCH $Kriterium") 'Suche'
    $u = @()
    foreach ($z in $r.Zeilen) {
        if ($z -match '^\* SEARCH(.*)$') { $u += @($Matches[1].Trim() -split '\s+' | Where-Object { $_ } | ForEach-Object { [long]$_ }) }
    }
    return @($u | Sort-Object)
}

# ---------- Abgleich ----------
function HoleMails($Liste) {
    $z = LadeZustand
    $neu = 0; $rest = [int]$Config.max_mails_pro_lauf
    foreach ($wunsch in $Config.ordner) {
        $o = @($Liste | Where-Object { $_.Name -eq $wunsch })
        if (-not $o.Count) { Melde "Ordner '$wunsch' gibt es im Postfach nicht, uebersprungen."; continue }
        $r = Befehl @('EXAMINE ', (Zitat $o[0].Roh)) "Ordner $wunsch"
        $gueltig = '0'; $gesamt = '?'; $naechste = [long]1
        foreach ($l in $r.Zeilen) {
            if ($l -match 'UIDVALIDITY (\d+)') { $gueltig = $Matches[1] }
            if ($l -match 'UIDNEXT (\d+)') { $naechste = [long]$Matches[1] }
            if ($l -match '^\* (\d+) EXISTS') { $gesamt = $Matches[1] }
        }
        $schluessel = "$wunsch|$gueltig"
        $letzte = [long]0
        if ($z.ContainsKey($schluessel)) { $letzte = [long]$z[$schluessel] }
        if ($letzte -gt 0) {
            $uids = @(SucheUids "UID $($letzte + 1):*" | Where-Object { $_ -gt $letzte })
        } else {
            $seit = (Get-Date).AddDays(-[int]$Config.tage_beim_ersten_lauf).ToString('d-MMM-yyyy', [Globalization.CultureInfo]::InvariantCulture)
            $uids = @(SucheUids "SINCE $seit")
        }
        Melde "Ordner '$wunsch': $gesamt Mails insgesamt, $($uids.Count) davon neu fuer Mappenwerk."
        foreach ($uid in $uids) {
            if ($rest -le 0) { Melde 'Obergrenze pro Lauf erreicht, der Rest folgt beim naechsten Abgleich.'; break }
            $r = Befehl @("UID FETCH $uid (RFC822.SIZE)") 'Groesse'
            $groesse = 0
            foreach ($l in $r.Zeilen) { if ($l -match 'RFC822\.SIZE (\d+)') { $groesse = [long]$Matches[1] } }
            if ($groesse -gt ([long]$Config.max_mail_mb * 1MB)) {
                Melde "Mail $uid in '$wunsch' ist zu gross ($groesse Bytes), uebersprungen."
            } else {
                $r = Befehl @("UID FETCH $uid (BODY.PEEK[])") 'Mail lesen'
                if ($r.Literale.Count) {
                    $name = ('{0}_{1}_{2:D8}.eml' -f ($wunsch -replace '[^A-Za-z0-9]', '-'), $gueltig, $uid)
                    $ziel = Join-Path $Eingang $name
                    [IO.File]::WriteAllBytes($ziel + '.teil', [byte[]]$r.Literale[0])
                    Move-Item -LiteralPath ($ziel + '.teil') -Destination $ziel -Force
                    $neu++; $rest--
                }
            }
            $z[$schluessel] = [string]$uid
            SpeichereZustand $z
        }
        if (-not $uids.Count -and $letzte -eq 0 -and $naechste -gt 1) { $z[$schluessel] = [string]($naechste - 1); SpeichereZustand $z }
    }
    foreach ($o in @($Liste | Where-Object { $_.Name -like 'Spam*' -and -not ($Config.ordner -contains $_.Name) })) {
        $r = Befehl @('EXAMINE ', (Zitat $o.Roh)) "Ordner $($o.Name)"
        foreach ($l in $r.Zeilen) { if ($l -match '^\* (\d+) EXISTS') { Melde "Ordner '$($o.Name)': $($Matches[1]) Mails insgesamt (wird nur gezaehlt, nicht gelesen)." } }
    }
    return $neu
}
function LegeEntwuerfeAb($Liste) {
    $dateien = @(Get-ChildItem -LiteralPath $Ausgang -Filter '*.eml' -File)
    if (-not $dateien.Count) { return 0 }
    $o = Entwurfsordner $Liste
    $anzahl = 0
    foreach ($d in $dateien) {
        try {
            $bytes = [IO.File]::ReadAllBytes($d.FullName)
            $ende = $Latin1.GetString($bytes, [Math]::Max(0, $bytes.Length - 200), [Math]::Min(200, $bytes.Length)).TrimEnd()
            if (-not $ende.EndsWith('--')) { throw 'Datei ist noch unvollstaendig, naechster Versuch beim naechsten Abgleich' }
            $kopf = $Latin1.GetString($bytes, 0, [Math]::Min($bytes.Length, 16384))
            if ($kopf -notmatch '(?im)^Message-ID:\s*(<[^>\s"\\]+>)') { throw 'keine Message-ID in der Datei' }
            $id = $Matches[1]
            [void](Befehl @('EXAMINE ', (Zitat $o.Roh)) 'Entwurfsordner')
            if (-not @(SucheUids "HEADER Message-ID $(Zitat $id)").Count) {
                [void](Befehl @(('APPEND ' + (Zitat $o.Roh) + ' (\Seen \Draft) '), $bytes) 'Entwurf ablegen')
                [void](Befehl @('EXAMINE ', (Zitat $o.Roh)) 'Entwurfsordner')
                if (-not @(SucheUids "HEADER Message-ID $(Zitat $id)").Count) { Melde "Hinweis: $($d.Name) wurde vom Server angenommen, die Suche zeigt den Entwurf noch nicht." }
            }
            Move-Item -LiteralPath $d.FullName -Destination (Join-Path $Abgelegt $d.Name) -Force
            Melde "Entwurf abgelegt in '$($o.Name)': $($d.Name)"
            $anzahl++
        } catch { Melde "FEHLER bei Entwurf $($d.Name): $($_.Exception.Message)" }
    }
    return $anzahl
}
function Abgleich {
    if (-not (Test-Path $Zugang)) { throw 'Noch nicht eingerichtet. Bitte zuerst 1_EINRICHTEN.bat starten.' }
    $cred = Import-Clixml $Zugang
    Verbinde
    try {
        Anmelden $cred
        $liste = @(OrdnerListe)
        $m = HoleMails $liste
        $e = LegeEntwuerfeAb $liste
        Melde "OK: $m neue Mails geholt, $e Entwuerfe abgelegt."
    } finally { Abmelden }
    PruefeZeitplan
}
# Nur fertige Entwuerfe ablegen. Liegt nichts bereit, wird der Mailserver gar nicht kontaktiert.
function Ablegen {
    if (-not @(Get-ChildItem -LiteralPath $Ausgang -Filter '*.eml' -File).Count) { return }
    if (-not (Test-Path $Zugang)) { throw 'Noch nicht eingerichtet. Bitte zuerst 1_EINRICHTEN.bat starten.' }
    $cred = Import-Clixml $Zugang
    Verbinde
    try {
        Anmelden $cred
        $e = LegeEntwuerfeAb @(OrdnerListe)
        Melde "OK: $e Entwuerfe abgelegt."
    } finally { Abmelden }
}

# ---------- Zeitplan ----------
function Zeitplan { return "$($Config.uhrzeit_abgleich)|$($Config.uhrzeit_entwuerfe)" }
function SetzeZeitplan {
    $einst = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 15)
    foreach ($a in @(@($Aufgabe, 'abgleich', $Config.uhrzeit_abgleich), @($Aufgabe2, 'ablegen', $Config.uhrzeit_entwuerfe))) {
        $arg = '-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + (Join-Path $PSScriptRoot 'Postfach-Bruecke.ps1') + '" -Modus ' + $a[1]
        $aktion = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument $arg
        $uhr = [datetime]::ParseExact([string]$a[2], 'HH:mm', [Globalization.CultureInfo]::InvariantCulture)
        $takt = New-ScheduledTaskTrigger -Daily -At $uhr
        [void](Register-ScheduledTask -TaskName $a[0] -Action $aktion -Trigger $takt -Settings $einst -Description 'Mappenwerk: Suchmails holen bzw. Bewerbungsentwuerfe ablegen. Versendet nichts.' -Force)
    }
    $z = LadeZustand; $z['zeitplan'] = (Zeitplan); SpeichereZustand $z
    Melde "Zeitplan aktiv: Mails holen taeglich $($Config.uhrzeit_abgleich) Uhr, fertige Entwuerfe ablegen $($Config.uhrzeit_entwuerfe) Uhr."
}
# Uebernimmt geaenderte Uhrzeiten aus config.json, aber nur wenn die Automatik eingeschaltet ist
function PruefeZeitplan {
    if (-not (Get-Command Get-ScheduledTask -ErrorAction SilentlyContinue)) { return }
    if (-not (Get-ScheduledTask -TaskName $Aufgabe -ErrorAction SilentlyContinue)) { return }
    if ((LadeZustand)['zeitplan'] -eq (Zeitplan)) { return }
    try { SetzeZeitplan } catch { Melde "FEHLER beim Zeitplan: $($_.Exception.Message)" }
}

# ---------- Einrichten ----------
# Fragt nur, was in config.json noch leer ist, und traegt es dort ein (nie das Passwort)
function FrageKontodaten {
    $neu = $false
    if (-not $Config.adresse) {
        $Config.adresse = (Read-Host '  E-Mail-Adresse des Postfachs').Trim(); $neu = $true
    }
    if ($Config.adresse -notmatch '^[^@\s]+@[^@\s]+\.[^@\s]+$') { throw 'Das ist keine gueltige E-Mail-Adresse. Bitte noch einmal starten.' }
    if (-not $Config.server) {
        $domain = ($Config.adresse -split '@')[1].ToLowerInvariant()
        if ($domain -match '^gmx\.') { $Config.server = 'imap.gmx.net' }
        elseif ($domain -eq 'web.de') { $Config.server = 'imap.web.de' }
        else { $Config.server = (Read-Host '  IMAP-Server deines Anbieters (z. B. imap.example.org)').Trim() }
        if (-not $Config.server) { throw 'Ohne IMAP-Server geht es nicht. Er steht in der Hilfe deines Anbieters.' }
        $neu = $true
    }
    if ($neu) { [IO.File]::WriteAllText($ConfigDatei, ($Config | ConvertTo-Json), $Utf8) }
}
function Einrichten {
    FrageKontodaten
    Write-Host ''
    Write-Host "  Postfach-Bruecke fuer $($Config.adresse) einrichten" -ForegroundColor Cyan
    Write-Host '  Das Passwort wird nur auf diesem PC gespeichert, von Windows verschluesselt.'
    Write-Host '  Beim Tippen oder Einfuegen (Rechtsklick) erscheinen nur Sternchen.'
    Write-Host ''
    $pw = Read-Host '  Passwort des Postfachs (oder anwendungsspezifisches Passwort)' -AsSecureString
    $cred = New-Object Management.Automation.PSCredential([string]$Config.adresse, $pw)
    Verbinde
    try {
        Anmelden $cred
        $liste = @(OrdnerListe)
        $entw = Entwurfsordner $liste
    } finally { Abmelden }
    [void](New-Item -ItemType Directory -Force -Path $Lokal)
    $cred | Export-Clixml -Path $Zugang
    Melde ('Zugang eingerichtet. Ordner im Postfach: ' + (($liste | ForEach-Object { $_.Name }) -join ', ') + ". Entwuerfe kommen in '$($entw.Name)'.")
    Abgleich
    if (Get-Command Register-ScheduledTask -ErrorAction SilentlyContinue) { SetzeZeitplan }
    Write-Host ''
    Write-Host '  Fertig. Schreib Claude im Thread kurz: eingerichtet' -ForegroundColor Green
}
function AutomatikAus {
    foreach ($n in @($Aufgabe, $Aufgabe2)) { Unregister-ScheduledTask -TaskName $n -Confirm:$false -ErrorAction SilentlyContinue }
    if (Test-Path $Zugang) { Remove-Item -LiteralPath $Zugang }
    Melde 'Automatik ausgeschaltet und gespeichertes Passwort von diesem PC entfernt.'
}

foreach ($p in @($Eingang, $Ausgang, $Abgelegt, (Split-Path -Parent $LogDatei))) { [void](New-Item -ItemType Directory -Force -Path $p) }
try {
    switch ($Modus) {
        'einrichten'    { Einrichten }
        'abgleich'      { Abgleich }
        'ablegen'       { Ablegen }
        'automatik-aus' { AutomatikAus }
    }
    exit 0
} catch {
    $m = $_.Exception.Message
    if ($_.Exception.InnerException) { $m = $_.Exception.InnerException.Message }
    Melde "FEHLER: $m"
    if ($m -match 'Anmeldung abgelehnt') {
        Write-Host '  Moegliche Gruende: Tippfehler, IMAP beim Anbieter noch nicht eingeschaltet,'
        Write-Host '  oder der Anbieter verlangt ein anwendungsspezifisches Passwort (siehe LIESMICH).'
    }
    exit 1
}
