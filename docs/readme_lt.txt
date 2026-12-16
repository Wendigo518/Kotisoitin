Kotisoitin 3.1.1    •    Lietuvių
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Tinklas
Prijunkite garso įrenginį. Telefoną ir kompiuterį prijunkite prie to paties patikimo namų tinklo. Jei reikia, pasirinkite kompiuterio IPv4 adresą. Kiti tinklo įrenginiai gali valdyti grotuvą be slaptažodžio.
Išskleiskite visą ZIP į rašymui tinkamą aplanką ir paleiskite Kotisoitin.exe.

02   Užkarda   /   Tikrinti dar kartą
Windows sauga → Užkarda ir tinklo apsauga → Leisti programą → Keisti parametrus → Leisti kitą programą. Leiskite šį app\python.exe tik privačiame tinkle. Neišjunkite užkardos ir neperadresuokite maršrutizatoriaus prievadų.

Atnaujinkite telefono įrenginių sąrašą ir pasirinkite Kotisoitin. ✓ rodo užklausą per pastarąsias 120 sekundžių. Taisyklė negarantuoja ryšio. Patikrinkite tinklo profilį, kelią ir svečių tinklo izoliaciją.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Užkarda → Tikrinti dar kartą
Telefono naršyklėje atverkite žemiau esantį adresą. Kotisoitin OK patvirtina tik TCP. UDP reikia įrenginių paieškos. Tikrinimas nuostatų nekeičia.
Užkarda → http://<PC IPv4>:49154/test

03   Groti   /   Pristabdyti   /   Stabdyti
Leiskite UPnP programai pasiekti muziką ir vietinį tinklą. Pasirinkite Kotisoitin ir paleiskite vietinę dainą. Tas pats telefonas teikia failą per HTTP ir valdo eilę. Prasukimo nėra. Nenutrūkstamam grojimui reikia vienodo dažnio ir iš anksto perduoto kito kūrinio.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Garso įrenginys   /   Numatytasis įrenginys   /   Bendras
Prieš keisdami įrenginį sustabdykite grojimą. Pradėkite tyliai. Bendru režimu Windows gali keisti dažnį. Exclusive prašo pradinio stereo dažnio. Jei nepavyksta, užverkite kitus grotuvus arba rinkitės bendrą režimą.

WASAPI Exclusive → 2 ch
⚠ Sumažinkite stiprintuvo garsą. Skaitmeninis lygis liks 100 % net paleidus iš naujo. Tęsti?

Stabdyti → Garso įrenginys → WASAPI Exclusive → Taip → Groti

05   Bandomasis garsas   /   Buferis   /   Trūkiai
440 Hz · 12 s · Bendras
Slankiklis reguliuoja bendrą garsumą. Testas pakeičia kūrinį be telefono. Buferis rodo sekundes, skaitikliai rodo ištuštėjimus ir tvarkyklės trūkius. Jei stringa srautas, tikrinkite Wi-Fi.

06   Kalba   /   Automatiškai   /   Tema   /   Visas ekranas
Lange rinkitės kalbą ir temą. Automatiškai naudojama Windows kalba arba anglų kalba. Analizatorius rodo spektrą. Viršelis, pavadinimas ir laiko juosta priklauso nuo metaduomenų. Dukart spustelėkite tuščią vietą visam ekranui, bet kurią vietą grįžimui.

Tema → Žalia / Raudona / Geltona
Spektras (20 Hz – 20 kHz) / Išjungta
F11 → Visas ekranas   •   Esc ↩

07   Slėpti   /   Rodyti grotuvą   /   Išeiti   /   Paleisti su Windows
Sumažinus grotuvas paslepiamas prie laikrodžio. Spustelėkite atverti, dešiniuoju mygtuku valdyti ir išeiti. X užveria. Automatinis paleidimas prideda Windows naudotojo įrašą. Prieš perkeldami ar šalindami išjunkite.

08   settings.json   /   Vianhaku.cmd   /   Žinynas
Nuostatos, vietinis IP ir įrenginio vardas saugomi programos aplanke. Norėdami atkurti, išeikite ir pervardykite settings.json. Dalinkitės tik pradiniu ZIP. Jei nepasileidžia, atverkite Vianhaku.cmd ir tikrinkite failus. Paslėpkite adresus ir asmeninius kelius.

Žinynas → docs/readme_lt.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Groti / Pristabdyti
