Kotisoitin 3.1.1    •    Latviešu
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Tīkls
Pievienojiet audioierīci. Tālrunim un datoram jābūt vienā uzticamā mājas tīklā. Ja vajag, izvēlieties datora IPv4 adresi. Citi tīkla dalībnieki var vadīt atskaņošanu bez paroles.
Izpakojiet visu ZIP rakstāmā mapē un palaidiet Kotisoitin.exe.

02   Ugunsmūris   /   Pārbaudīt vēlreiz
Windows drošība → Ugunsmūris un tīkla aizsardzība → Atļaut programmu → Mainīt iestatījumus → Atļaut citu programmu. Atļaujiet šo app\python.exe tikai privātā tīklā. Neizslēdziet ugunsmūri un nepāradresējiet maršrutētāja portus.

Atjaunojiet ierīču sarakstu tālrunī un izvēlieties Kotisoitin. ✓ nozīmē pieprasījumu pēdējo 120 sekunžu laikā. Kārtula negarantē savienojumu. Pārbaudiet tīkla profilu, ceļu un viesu tīkla izolāciju.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Ugunsmūris → Pārbaudīt vēlreiz
Atveriet zemāk redzamo adresi tālruņa pārlūkā. Kotisoitin OK apstiprina tikai TCP. UDP vajadzīga ierīču meklēšana. Pārbaude nemaina iestatījumus.
Ugunsmūris → http://<PC IPv4>:49154/test

03   Atskaņot   /   Pauze   /   Apturēt
Atļaujiet UPnP lietotnei piekļūt mūzikai un lokālajam tīklam. Izvēlieties Kotisoitin un atskaņojiet vietējo dziesmu. Tas pats tālrunis nodrošina failu pa HTTP un pārvalda rindu. Pārtīšana nav pieejama. Atskaņošanai bez pauzēm vajag vienādu frekvenci un nākamo dziesmu iepriekš.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Audioierīce   /   Noklusējuma ierīce   /   Koplietots
Pirms ierīces maiņas apturiet atskaņošanu. Sāciet klusi. Koplietotā režīmā Windows var mainīt frekvenci. Exclusive pieprasa sākotnējo stereo frekvenci. Kļūdas gadījumā aizveriet citus atskaņotājus vai izvēlieties koplietoto režīmu.

WASAPI Exclusive → 2 ch
⚠ Samaziniet pastiprinātāja skaļumu. Digitālais līmenis paliks 100 % arī pēc restartēšanas. Turpināt?

Apturēt → Audioierīce → WASAPI Exclusive → Jā → Atskaņot

05   Testa skaņa   /   Buferis   /   Pārrāvumi
440 Hz · 12 s · Koplietots
Slīdnis regulē koplietoto skaļumu. Tests aizstāj dziesmu bez tālruņa. Buferis rāda sekundes, skaitītāji tukša bufera gadījumus un draivera pārrāvumus. Ja straume pārtrūkst, pārbaudiet Wi-Fi.

06   Valoda   /   Automātiski   /   Dizains   /   Pilnekrāns
Logā izvēlieties valodu un dizainu. Automātiskā izvēle izmanto Windows valodu vai angļu valodu. Analizators rāda spektru. Vāks, nosaukums un laika josla atkarīgi no metadatiem. Dubultklikšķis tukšumā atver pilnekrānu, jebkur citur atgriež logu.

Dizains → Zaļš / Sarkans / Dzeltens
Spektrs (20 Hz – 20 kHz) / Izslēgts
F11 → Pilnekrāns   •   Esc ↩

07   Paslēpt   /   Rādīt atskaņotāju   /   Iziet   /   Palaist kopā ar Windows
Minimizējot atskaņotājs pazūd pie pulksteņa. Klikšķis to atver, labā poga ļauj vadīt un iziet. X aizver. Automātiskā palaišana pievieno lietotāja Windows ierakstu. Izslēdziet to pirms pārvietošanas vai dzēšanas.

08   settings.json   /   Vianhaku.cmd   /   Palīdzība
Iestatījumi, vietējā IP un ierīces nosaukums glabājas programmas mapē. Lai atiestatītu, izejiet un pārdēvējiet settings.json. Kopīgojiet tikai sākotnējo ZIP. Ja neizdodas palaist, atveriet Vianhaku.cmd un pārbaudiet failus. Paslēpiet adreses un personiskos ceļus.

Palīdzība → docs/readme_lv.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Atskaņot / Pauze
