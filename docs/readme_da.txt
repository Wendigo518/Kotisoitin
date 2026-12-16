Kotisoitin 3.1.1    •    Dansk
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Netværk
Tilslut lydenheden først. Brug samme betroede hjemmenetværk på telefon og pc. Vælg om nødvendigt pc’ens IPv4-adresse. Andre enheder på nettet kan styre uden adgangskode.
Pak hele ZIP-filen ud i en skrivbar mappe og kør Kotisoitin.exe.

02   Firewall   /   Tjek igen
Åbn Windows Sikkerhed → Firewall og netværksbeskyttelse → Tillad en app → Skift indstillinger → Tillad en anden app. Tillad denne app\python.exe kun på private netværk. Behold firewallen aktiv. Videresend ingen porte på routeren.

Opdater telefonens enhedsliste og vælg Kotisoitin. ✓ viser en anmodning inden for 120 sekunder. En regel garanterer ikke adgang. Kontrollér netværksprofil, filsti og isolering på gæstenettet.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Tjek igen
Åbn adressen nedenfor i telefonens browser. Kotisoitin OK bekræfter kun TCP. UDP kræver enhedssøgning. Ingen indstillinger ændres.
Firewall → http://<PC IPv4>:49154/test

03   Afspil   /   Pause   /   Stop
Giv telefonens UPnP-app adgang til musik og lokalnet. Vælg Kotisoitin som afspiller og start et lokalt nummer. Samme telefon leverer filen via HTTP og styrer køen. Ingen spoling. Afspilning uden pauser kræver samme frekvens og næste nummer på forhånd.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Lydenhed   /   Standardenhed   /   Delt
Stop før enhedsskift. Start med lav lyd. Windows kan omsample i delt tilstand. Exclusive bruger kildens frekvens i stereo. Ved fejl luk andre afspillere eller vælg delt tilstand.

WASAPI Exclusive → 2 ch
⚠ Skru ned for forstærkeren. Digital lyd låses til 100 % også efter genstart. Fortsæt?

Stop → Lydenhed → WASAPI Exclusive → Ja → Afspil

05   Testtone   /   Buffer   /   Lydudfald
440 Hz · 12 s · Delt
Skyderen styrer delt lydstyrke. Testtonen erstatter nummeret uden telefon. Bufferen viser sekunder, tællerne tom buffer og driverudfald. Kontrollér Wi-Fi ved streamingudfald.

06   Sprog   /   Automatisk   /   Tema   /   Fuld skærm
Vælg sprog og tema i vinduet. Automatisk følger Windows med engelsk som reserve. Analysatoren viser spektret. Omslag, titel og tidslinje afhænger af metadata. Dobbeltklik på tom plads for fuld skærm og hvor som helst for at gå tilbage.

Tema → Grøn / Rød / Gul
Spektrum (20 Hz – 20 kHz) / Fra
F11 → Fuld skærm   •   Esc ↩

07   Skjul   /   Vis afspiller   /   Afslut   /   Start med Windows
Minimering skjuler afspilleren ved uret. Klik for at vise, højreklik for styring og afslutning. X afslutter. Autostart tilføjer en Windows-post for brugeren. Slå det fra før flytning eller sletning.

08   settings.json   /   Vianhaku.cmd   /   Hjælp
Indstillinger, lokal IP og enhedsnavn gemmes i programmappen. Afslut og omdøb settings.json for at nulstille. Del kun det oprindelige ZIP-arkiv. Kør Vianhaku.cmd ved startfejl og kontrollér filerne. Skjul adresser og brugerstier før deling.

Hjælp → docs/readme_da.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Afspil / Pause
