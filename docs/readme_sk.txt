Kotisoitin 3.1.1    •    Slovenčina
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Sieť
Pripojte zvukové zariadenie. Telefón a počítač pripojte k rovnakej dôveryhodnej domácej sieti. Ak treba, vyberte IPv4 počítača. Iné zariadenia v sieti môžu ovládať prehrávač bez hesla.
Rozbaľte celý ZIP do priečinka s právom zápisu a spustite Kotisoitin.exe.

02   Firewall   /   Znova overiť
Zabezpečenie Windows → Firewall a ochrana siete → Povoliť aplikáciu → Zmeniť nastavenia → Povoliť inú aplikáciu. Povoľte tento app\python.exe len v súkromnej sieti. Firewall nevypínajte a nepresmerujte porty smerovača.

Obnovte zoznam v telefóne a vyberte Kotisoitin. ✓ označuje požiadavku za posledných 120 sekúnd. Pravidlo nezaručuje spojenie. Overte profil siete, cestu a izoláciu hostí.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Znova overiť
V prehliadači telefónu otvorte adresu nižšie. Kotisoitin OK potvrdzuje len TCP. Pre UDP vyhľadajte zariadenia. Kontrola nemení nastavenia.
Firewall → http://<PC IPv4>:49154/test

03   Prehrať   /   Pauza   /   Zastaviť
Povoľte aplikácii UPnP prístup k hudbe a miestnej sieti. Vyberte Kotisoitin ako prehrávač a spustite miestnu skladbu. Ten istý telefón poskytuje súbor cez HTTP a riadi poradie. Bez pretáčania. Plynulý prechod vyžaduje rovnakú frekvenciu a ďalšiu skladbu vopred.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Zvukové zariadenie   /   Predvolené zariadenie   /   Zdieľaný
Pred zmenou zariadenia zastavte prehrávanie. Začnite potichu. Windows môže v zdieľanom režime zmeniť frekvenciu. Exclusive žiada pôvodnú frekvenciu v stereu. Pri chybe zatvorte iné prehrávače alebo použite zdieľaný režim.

WASAPI Exclusive → 2 ch
⚠ Stíšte zosilňovač. Digitálna úroveň zostane na 100 % aj po reštarte. Pokračovať?

Zastaviť → Zvukové zariadenie → WASAPI Exclusive → Áno → Prehrať

05   Skúšobný tón   /   Vyrovnávacia pamäť   /   Výpadky
440 Hz · 12 s · Zdieľaný
Posuvník riadi zdieľanú hlasitosť. Test nahradí skladbu bez telefónu. Pamäť udáva sekundy, počítadlá vyprázdnenia a výpadky ovládača. Pri problémoch s prenosom overte Wi-Fi.

06   Jazyk   /   Automaticky   /   Motív   /   Celá obrazovka
V okne vyberte jazyk a motív. Automaticky sa použije jazyk Windows alebo angličtina. Analyzátor zobrazuje spektrum. Obal, názov a čas závisia od metadát. Dvojklik na prázdne miesto zväčší zobrazenie, dvojklik kdekoľvek ho vráti.

Motív → Zelený / Červený / Žltý
Spektrum (20 Hz – 20 kHz) / Vypnuté
F11 → Celá obrazovka   •   Esc ↩

07   Skryť   /   Zobraziť prehrávač   /   Ukončiť   /   Spustiť s Windows
Minimalizácia skryje prehrávač pri hodinách. Kliknutím ho obnovíte, pravým tlačidlom ovládate a ukončíte. X zatvorí. Automatické spustenie pridá záznam používateľa Windows. Pred presunom alebo odstránením ho vypnite.

08   settings.json   /   Vianhaku.cmd   /   Pomocník
Nastavenia, miestna IP a názov zariadenia sú v priečinku programu. Na obnovenie ukončite program a premenujte settings.json. Zdieľajte len pôvodný ZIP. Pri chybe spustite Vianhaku.cmd a overte súbory. Skryte adresy a používateľské cesty.

Pomocník → docs/readme_sk.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Prehrať / Pauza
