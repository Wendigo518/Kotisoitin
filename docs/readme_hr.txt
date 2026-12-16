Kotisoitin 3.1.1    •    Hrvatski
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Mreža
Priključite audiouređaj. Telefon i računalo povežite na istu pouzdanu kućnu mrežu. Po potrebi odaberite IPv4 računala. Ostali uređaji u mreži mogu upravljati bez lozinke.
Raspakirajte cijeli ZIP u mapu s pravom pisanja i pokrenite Kotisoitin.exe.

02   Vatrozid   /   Provjeri ponovno
Sigurnost u sustavu Windows → Vatrozid i zaštita mreže → Dopusti aplikaciju → Promijeni postavke → Dopusti drugu aplikaciju. Dopustite ovaj app\python.exe samo na privatnoj mreži. Ne isključujte vatrozid i ne prosljeđujte portove usmjerivača.

Osvježite popis na telefonu i odaberite Kotisoitin. ✓ označava zahtjev u posljednjih 120 sekundi. Pravilo ne jamči vezu. Provjerite profil mreže, putanju i izolaciju mreže za goste.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Vatrozid → Provjeri ponovno
Otvorite donju adresu u pregledniku telefona. Kotisoitin OK potvrđuje samo TCP. Za UDP potražite uređaje. Provjera ne mijenja postavke.
Vatrozid → http://<PC IPv4>:49154/test

03   Reproduciraj   /   Pauza   /   Zaustavi
Aplikaciji UPnP dopustite pristup glazbi i lokalnoj mreži. Odaberite Kotisoitin i pokrenite lokalnu pjesmu. Isti telefon šalje datoteku putem HTTP-a i upravlja redom. Nema premotavanja. Prijelaz bez stanke zahtijeva istu frekvenciju i sljedeću pjesmu unaprijed.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Audiouređaj   /   Zadani uređaj   /   Dijeljeno
Prije promjene uređaja zaustavite reprodukciju. Počnite tiho. Windows može mijenjati frekvenciju u dijeljenom načinu. Exclusive traži izvornu frekvenciju u stereotehnici. Ako ne uspije, zatvorite druge reproduktore ili koristite dijeljeni način.

WASAPI Exclusive → 2 ch
⚠ Stišajte pojačalo. Digitalna razina ostaje na 100 % i nakon ponovnog pokretanja. Nastaviti?

Zaustavi → Audiouređaj → WASAPI Exclusive → Da → Reproduciraj

05   Probni ton   /   Međuspremnik   /   Prekidi
440 Hz · 12 s · Dijeljeno
Klizač podešava dijeljenu glasnoću. Test zamjenjuje pjesmu bez telefona. Međuspremnik prikazuje sekunde, brojači pražnjenja i prekide upravljačkog programa. Ako prijenos zapinje, provjerite Wi-Fi.

06   Jezik   /   Automatski   /   Tema   /   Cijeli zaslon
U prozoru odaberite jezik i temu. Automatski se bira jezik sustava Windows ili engleski. Analizator prikazuje spektar. Omot, naslov i vrijeme ovise o metapodacima. Dvoklik na prazno mjesto povećava prikaz, dvoklik bilo gdje vraća prozor.

Tema → Zelena / Crvena / Žuta
Spektar (20 Hz – 20 kHz) / Isključeno
F11 → Cijeli zaslon   •   Esc ↩

07   Sakrij   /   Prikaži reproduktor   /   Izlaz   /   Pokreni sa sustavom Windows
Minimiziranje skriva reproduktor uz sat. Klik ga prikazuje, desni klik nudi upravljanje i izlaz. X zatvara. Automatsko pokretanje dodaje korisnički zapis u Windows. Isključite prije premještanja ili brisanja.

08   settings.json   /   Vianhaku.cmd   /   Pomoć
Postavke, lokalni IP i naziv uređaja ostaju u mapi programa. Za resetiranje izađite i preimenujte settings.json. Dijelite samo izvorni ZIP. Ako se program ne pokreće, otvorite Vianhaku.cmd i provjerite datoteke. Sakrijte adrese i korisničke putanje.

Pomoć → docs/readme_hr.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Reproduciraj / Pauza
