Kotisoitin 3.1.1    •    Nederlands
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Netwerk
Sluit eerst het audioapparaat aan. Verbind telefoon en pc met hetzelfde vertrouwde thuisnetwerk. Kies zo nodig het IPv4-adres van de pc. Andere apparaten op dit netwerk kunnen zonder wachtwoord de speler bedienen.
Pak de hele ZIP uit in een beschrijfbare map en start Kotisoitin.exe.

02   Firewall   /   Opnieuw testen
Open Windows-beveiliging → Firewall- en netwerkbeveiliging → Een app toestaan → Instellingen wijzigen → Een andere app toestaan. Sta deze app\python.exe alleen toe op privénetwerken. Laat de firewall aan. Stuur geen routerpoorten door.

Vernieuw de apparatenlijst op de telefoon en kies Kotisoitin. ✓ betekent een verzoek in de laatste 120 seconden. Een regel garandeert geen toegang. Controleer netwerkprofiel, bestandspad en gastnetwerkisolatie.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Opnieuw testen
Open het onderstaande adres in de browser van je telefoon. Kotisoitin OK bevestigt alleen TCP. Zoek apparaten voor UDP. De test wijzigt geen instellingen.
Firewall → http://<PC IPv4>:49154/test

03   Afspelen   /   Pauze   /   Stoppen
Geef de UPnP-app toegang tot muziek en het lokale netwerk. Kies Kotisoitin als speler en start een lokaal nummer. Dezelfde telefoon levert het bestand via HTTP en beheert de wachtrij. Geen spoelen. Naadloos afspelen vereist dezelfde samplefrequentie en vooraf het volgende nummer.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Audioapparaat   /   Standaardapparaat   /   Gedeeld
Stop voor je van apparaat wisselt. Begin zacht. Windows kan de frequentie aanpassen in gedeelde modus. Exclusive vraagt de bronfrequentie in stereo. Sluit bij fouten andere spelers of kies gedeelde modus.

WASAPI Exclusive → 2 ch
⚠ Zet de versterker zachter. Het digitale niveau blijft ook na herstart op 100%. Doorgaan?

Stoppen → Audioapparaat → WASAPI Exclusive → Ja → Afspelen

05   Testtoon   /   Buffer   /   Uitval
440 Hz · 12 s · Gedeeld
De schuif regelt het gedeelde volume. De testtoon vervangt het nummer zonder telefoon. De buffer toont seconden, de tellers lege buffers en driveruitval. Controleer wifi bij haperende streams.

06   Taal   /   Automatisch   /   Thema   /   Volledig scherm
Kies taal en thema in het venster. Automatisch volgt Windows en valt terug op Engels. De analyser toont het spectrum. Hoes, titel en tijdlijn hangen af van metadata. Dubbelklik op lege ruimte voor volledig scherm en ergens op het scherm om terug te keren.

Thema → Groen / Rood / Geel
Spectrum (20 Hz – 20 kHz) / Uit
F11 → Volledig scherm   •   Esc ↩

07   Verbergen   /   Speler tonen   /   Afsluiten   /   Starten met Windows
Minimaliseren verbergt de speler bij de klok. Klik voor herstel, rechtsklik voor bediening en afsluiten. X sluit af. Automatisch starten voegt een Windows-vermelding voor de gebruiker toe. Schakel dit uit vóór verplaatsen of verwijderen.

08   settings.json   /   Vianhaku.cmd   /   Help
Instellingen, lokaal IP en apparaatnaam staan in de programmamap. Sluit af en hernoem settings.json om te herstellen. Deel alleen de originele ZIP. Start bij fouten Vianhaku.cmd en controleer bestanden. Verberg adressen en gebruikerspaden voordat je fouten deelt.

Help → docs/readme_nl.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Afspelen / Pauze
