Kotisoitin 3.1.1    •    Slovenščina
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Omrežje
Priključite zvočno napravo. Telefon in računalnik povežite v isto zaupanja vredno domače omrežje. Po potrebi izberite IPv4 računalnika. Druge naprave v omrežju lahko upravljajo predvajanje brez gesla.
Celoten ZIP razširite v zapisljivo mapo in zaženite Kotisoitin.exe.

02   Požarni zid   /   Preveri znova
Varnost sistema Windows → Požarni zid in zaščita omrežja → Dovoli aplikacijo → Spremeni nastavitve → Dovoli drugo aplikacijo. Dovolite ta app\python.exe le v zasebnem omrežju. Ne izklapljajte požarnega zidu in ne preusmerjajte vrat usmerjevalnika.

Osvežite seznam na telefonu in izberite Kotisoitin. ✓ označuje zahtevo v zadnjih 120 sekundah. Pravilo ne jamči povezave. Preverite profil omrežja, pot in ločitev gostov.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Požarni zid → Preveri znova
Spodnji naslov odprite v brskalniku telefona. Kotisoitin OK potrdi le TCP. Za UDP poiščite naprave. Preverjanje ne spremeni nastavitev.
Požarni zid → http://<PC IPv4>:49154/test

03   Predvajaj   /   Premor   /   Ustavi
Aplikaciji UPnP dovolite dostop do glasbe in lokalnega omrežja. Izberite Kotisoitin in zaženite lokalno skladbo. Isti telefon ponuja datoteko prek HTTP in upravlja čakalno vrsto. Brez previjanja. Za neprekinjen prehod sta potrebni enaka frekvenca in vnaprej poslana naslednja skladba.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Zvočna naprava   /   Privzeta naprava   /   V skupni rabi
Pred menjavo naprave ustavite predvajanje. Začnite tiho. Windows lahko pri skupni rabi spremeni frekvenco. Exclusive zahteva izvorno frekvenco v stereu. Ob težavah zaprite druge predvajalnike ali uporabite skupno rabo.

WASAPI Exclusive → 2 ch
⚠ Znižajte glasnost ojačevalnika. Digitalna raven ostane na 100 % tudi po ponovnem zagonu. Nadaljujem?

Ustavi → Zvočna naprava → WASAPI Exclusive → Da → Predvajaj

05   Preizkusni ton   /   Medpomnilnik   /   Prekinitve
440 Hz · 12 s · V skupni rabi
Drsnik uravnava skupno glasnost. Preizkus nadomesti skladbo brez telefona. Medpomnilnik kaže sekunde, števca pa izpraznitve in prekinitve gonilnika. Pri težavah s pretokom preverite Wi-Fi.

06   Jezik   /   Samodejno   /   Tema   /   Cel zaslon
V oknu izberite jezik in temo. Samodejna izbira uporabi jezik Windows ali angleščino. Analizator kaže spekter. Ovitek, naslov in čas so odvisni od metapodatkov. Dvoklik praznega prostora razširi prikaz, dvoklik kjer koli ga povrne.

Tema → Zelena / Rdeča / Rumena
Spekter (20 Hz – 20 kHz) / Izklop
F11 → Cel zaslon   •   Esc ↩

07   Skrij   /   Prikaži predvajalnik   /   Izhod   /   Zaženi z Windows
Pomanjšanje skrije predvajalnik ob uri. Klik ga prikaže, desni klik omogoča upravljanje in izhod. X zapre. Samodejni zagon doda uporabniški vnos Windows. Pred premikom ali brisanjem ga izklopite.

08   settings.json   /   Vianhaku.cmd   /   Pomoč
Nastavitve, lokalni IP in ime naprave so v mapi programa. Za ponastavitev zaprite program in preimenujte settings.json. Delite le izvirni ZIP. Ob napaki zaženite Vianhaku.cmd in preverite datoteke. Zakrijte naslove in uporabniške poti.

Pomoč → docs/readme_sl.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Predvajaj / Premor
