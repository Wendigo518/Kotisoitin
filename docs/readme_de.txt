Kotisoitin 3.1.1    •    Deutsch
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Netzwerk
Audiogerät zuerst anschließen. Telefon und PC im selben vertrauenswürdigen Heimnetz verwenden. Bei Bedarf die IPv4-Adresse des PCs wählen. Andere Geräte im Netz können die Wiedergabe ohne Passwort steuern.
Die gesamte ZIP-Datei in einen beschreibbaren Ordner entpacken und Kotisoitin.exe starten.

02   Firewall   /   Erneut prüfen
Windows-Sicherheit → Firewall & Netzwerkschutz → Zugriff von App durch Firewall zulassen → Einstellungen ändern → Andere App zulassen. Diese app\python.exe nur für private Netze zulassen. Firewall eingeschaltet lassen. Keine Ports am Router weiterleiten.

Geräteliste am Handy aktualisieren und Kotisoitin wählen. ✓ zeigt eine Anfrage in den letzten 120 Sekunden. Eine Regel garantiert keinen Zugriff. Netzwerkprofil, Programmpfad und Gastnetz-Isolierung prüfen.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Erneut prüfen
Die Adresse unten im Handy-Browser öffnen. Kotisoitin OK bestätigt nur TCP. Für UDP die Gerätesuche starten. Die Prüfung ändert keine Einstellungen.
Firewall → http://<PC IPv4>:49154/test

03   Abspielen   /   Pause   /   Stopp
Der UPnP-App Zugriff auf Musik und lokales Netzwerk geben. Kotisoitin als Wiedergabegerät wählen und einen lokalen Titel starten. Dasselbe Handy liefert die Datei per HTTP und verwaltet die Warteschlange. Kein Spulen. Lückenlose Wechsel erfordern gleiche Abtastraten und den nächsten Titel vorab.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Audiogerät   /   Standardgerät   /   Geteilt
Vor dem Gerätewechsel stoppen. Leise beginnen. Im geteilten Modus kann Windows neu abtasten. Exclusive fordert die ursprüngliche Rate in Stereo an. Bei Problemen andere Player schließen oder den geteilten Modus wählen.

WASAPI Exclusive → 2 ch
⚠ Verstärker leiser stellen. Der Digitalpegel bleibt auch nach Neustarts bei 100 %. Fortfahren?

Stopp → Audiogerät → WASAPI Exclusive → Ja → Abspielen

05   Testton   /   Puffer   /   Aussetzer
440 Hz · 12 s · Geteilt
Der Regler steuert die geteilte Ausgabe. Der lokale Testton ersetzt den Titel ohne Handy. Puffer in Sekunden, Zähler für Leerläufe und Treiberaussetzer. Bei Streamingproblemen WLAN prüfen.

06   Sprache   /   Automatisch   /   Design   /   Vollbild
Sprache und Design im Fenster wählen. Automatisch folgt Windows, ersatzweise Englisch. Der Analysator zeigt das Spektrum. Cover, Titel und Zeitachse hängen von Metadaten ab. Doppelklick auf freie Fläche öffnet Vollbild, Doppelklick an beliebiger Stelle führt zurück.

Design → Grün / Rot / Gelb
Spektrum (20 Hz – 20 kHz) / Aus
F11 → Vollbild   •   Esc ↩

07   Ausblenden   /   Player anzeigen   /   Beenden   /   Mit Windows starten
Minimieren blendet den Player neben der Uhr aus. Klick öffnet ihn, Rechtsklick bietet Steuerung und Beenden. X beendet. Autostart erzeugt einen Windows-Eintrag für diesen Benutzer. Vor Verschieben oder Löschen deaktivieren.

08   settings.json   /   Vianhaku.cmd   /   Hilfe
Einstellungen, lokale IP und Gerätename liegen im Programmordner. Zum Zurücksetzen beenden und settings.json umbenennen. Nur die Original-ZIP teilen. Bei Startfehlern Vianhaku.cmd öffnen und Dateien prüfen. Vor Weitergabe Adressen und Benutzerpfade schwärzen.

Hilfe → docs/readme_de.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Abspielen / Pause
