Kotisoitin 3.1.1    •    Eesti
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Võrk
Ühenda heliseade. Kasuta telefonis ja arvutis sama usaldusväärset koduvõrku. Vajadusel vali arvuti IPv4-aadress. Teised võrguseadmed saavad mängijat juhtida paroolita.
Paki kogu ZIP kirjutatavasse kausta ja käivita Kotisoitin.exe.

02   Tulemüür   /   Kontrolli uuesti
Windowsi turve → Tulemüür ja võrgukaitse → Luba rakendus → Muuda sätteid → Luba teine rakendus. Luba selle kausta app\python.exe ainult privaatvõrgus. Jäta tulemüür sisse. Ära suuna ruuteri porte edasi.

Värskenda telefoni seadmete loendit ja vali Kotisoitin. ✓ näitab päringut viimase 120 sekundi jooksul. Reegel ei taga ühendust. Kontrolli võrguprofiili, failiteed ja külalisvõrgu eraldust.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Tulemüür → Kontrolli uuesti
Ava allolev aadress telefoni brauseris. Kotisoitin OK kinnitab vaid TCP-ühendust. UDP jaoks otsi seadmeid. Kontroll ei muuda sätteid.
Tulemüür → http://<PC IPv4>:49154/test

03   Esita   /   Paus   /   Peata
Anna UPnP-rakendusele juurdepääs muusikale ja kohtvõrgule. Vali mängijaks Kotisoitin ja käivita kohalik lugu. Sama telefon jagab faili HTTP kaudu ja haldab järjekorda. Kerimist pole. Pausideta vahetus vajab sama sagedust ja järgmise loo eelnevat saatmist.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Heliseade   /   Vaikeseade   /   Ühiskasutus
Peata enne seadme vahetust. Alusta vaikselt. Windows võib ühiskasutuses sagedust muuta. Exclusive küsib algset sagedust stereos. Tõrke korral sulge teised mängijad või kasuta ühiskasutust.

WASAPI Exclusive → 2 ch
⚠ Keera võimendi vaiksemaks. Digitaalne tase jääb 100% peale ka pärast taaskäivitust. Jätkata?

Peata → Heliseade → WASAPI Exclusive → Jah → Esita

05   Testheli   /   Puhver   /   Katkestused
440 Hz · 12 s · Ühiskasutus
Liugur reguleerib jagatud helitugevust. Testheli asendab loo ilma telefonita. Puhver näitab sekundeid, loendurid tühjenemisi ja draiveri katkestusi. Voohäire korral kontrolli Wi-Fi ühendust.

06   Keel   /   Automaatne   /   Teema   /   Täisekraan
Vali aknas keel ja teema. Automaatne järgib Windowsi, varukeel on inglise. Analüsaator näitab spektrit. Kaas, pealkiri ja ajariba sõltuvad metaandmetest. Täisekraaniks topeltklõpsa tühjal alal, naasmiseks suvalises kohas.

Teema → Roheline / Punane / Kollane
Spekter (20 Hz – 20 kHz) / Väljas
F11 → Täisekraan   •   Esc ↩

07   Peida   /   Näita mängijat   /   Välju   /   Käivita koos Windowsiga
Minimeerimine peidab mängija kella juurde. Klõps avab, paremklõps võimaldab juhtida ja väljuda. X sulgeb. Automaatkäivitus lisab Windowsi kasutajakirje. Enne teisaldamist või kustutamist lülita see välja.

08   settings.json   /   Vianhaku.cmd   /   Abi
Seaded, kohalik IP ja seadme nimi on programmikaustas. Lähtestamiseks välju ja nimeta settings.json ümber. Jaga ainult algset ZIP-faili. Tõrke korral käivita Vianhaku.cmd ja kontrolli faile. Varja aadressid ja isiklikud failiteed.

Abi → docs/readme_et.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Esita / Paus
