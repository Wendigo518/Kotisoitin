Kotisoitin 3.1.1    •    Čeština
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Síť
Připojte zvukové zařízení. Telefon a počítač připojte ke stejné důvěryhodné domácí síti. Podle potřeby vyberte IPv4 počítače. Jiná zařízení v síti mohou ovládat přehrávač bez hesla.
Rozbalte celý ZIP do složky s právem zápisu a spusťte Kotisoitin.exe.

02   Firewall   /   Znovu ověřit
Zabezpečení Windows → Firewall a ochrana sítě → Povolit aplikaci → Změnit nastavení → Povolit jinou aplikaci. Povolte tento app\python.exe pouze v soukromé síti. Firewall nevypínejte a nepřesměrovávejte porty směrovače.

Obnovte seznam v telefonu a vyberte Kotisoitin. ✓ znamená požadavek za posledních 120 sekund. Pravidlo nezaručuje spojení. Zkontrolujte profil sítě, cestu a izolaci hostů.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Znovu ověřit
V prohlížeči telefonu otevřete adresu níže. Kotisoitin OK potvrzuje jen TCP. Pro UDP vyhledejte zařízení. Kontrola nemění nastavení.
Firewall → http://<PC IPv4>:49154/test

03   Přehrát   /   Pauza   /   Zastavit
Povolte aplikaci UPnP přístup k hudbě a místní síti. Vyberte Kotisoitin jako přehrávač a spusťte místní skladbu. Stejný telefon poskytuje soubor přes HTTP a řídí frontu. Bez přetáčení. Plynulý přechod vyžaduje stejnou frekvenci a další skladbu předem.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Zvukové zařízení   /   Výchozí zařízení   /   Sdílený
Před změnou zařízení zastavte přehrávání. Začněte potichu. Windows může ve sdíleném režimu změnit frekvenci. Exclusive vyžaduje původní frekvenci ve stereu. Při chybě zavřete jiné přehrávače nebo použijte sdílený režim.

WASAPI Exclusive → 2 ch
⚠ Ztište zesilovač. Digitální úroveň zůstane na 100 % i po restartu. Pokračovat?

Zastavit → Zvukové zařízení → WASAPI Exclusive → Ano → Přehrát

05   Testovací tón   /   Vyrovnávací paměť   /   Výpadky
440 Hz · 12 s · Sdílený
Posuvník řídí sdílenou hlasitost. Test nahradí skladbu bez telefonu. Paměť udává sekundy, čítače vyprázdnění a výpadky ovladače. Při potížích s přenosem ověřte Wi-Fi.

06   Jazyk   /   Automaticky   /   Motiv   /   Celá obrazovka
V okně vyberte jazyk a motiv. Automaticky se použije jazyk Windows nebo angličtina. Analyzátor ukazuje spektrum. Obal, název a čas závisí na metadatech. Dvojklik na prázdné místo zvětší obraz, dvojklik kamkoli jej vrátí.

Motiv → Zelený / Červený / Žlutý
Spektrum (20 Hz – 20 kHz) / Vypnuto
F11 → Celá obrazovka   •   Esc ↩

07   Skrýt   /   Zobrazit přehrávač   /   Ukončit   /   Spustit s Windows
Minimalizace skryje přehrávač u hodin. Kliknutím jej obnovíte, pravým tlačítkem ovládáte a ukončíte. X zavře. Automatické spuštění přidá uživatelský záznam Windows. Před přesunem nebo smazáním ho vypněte.

08   settings.json   /   Vianhaku.cmd   /   Nápověda
Nastavení, místní IP a název zařízení jsou ve složce programu. Pro reset ukončete program a přejmenujte settings.json. Sdílejte pouze původní ZIP. Při chybě spusťte Vianhaku.cmd a ověřte soubory. Skryjte adresy a uživatelské cesty.

Nápověda → docs/readme_cs.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Přehrát / Pauza
