Kotisoitin 3.1.1    •    Magyar
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Hálózat
Csatlakoztassa a hangeszközt. A telefon és a PC ugyanazt a megbízható otthoni hálózatot használja. Szükség esetén válassza a PC IPv4-címét. A hálózat más eszközei jelszó nélkül vezérelhetik a lejátszót.
Bontsa ki a teljes ZIP-et írható mappába, majd indítsa el a Kotisoitin.exe fájlt.

02   Tűzfal   /   Új ellenőrzés
Windows biztonság → Tűzfal és hálózatvédelem → Alkalmazás engedélyezése → Beállítások módosítása → Másik alkalmazás engedélyezése. Ezt az app\python.exe fájlt csak magánhálózaton engedélyezze. Ne kapcsolja ki a tűzfalat és ne irányítson át portokat.

Frissítse a telefon eszközlistáját, válassza a Kotisoitin eszközt. A ✓ az elmúlt 120 másodpercben érkezett kérést jelzi. A szabály nem garantál kapcsolatot. Ellenőrizze a hálózati profilt, az útvonalat és a vendéghálózat elkülönítését.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Tűzfal → Új ellenőrzés
Nyissa meg az alábbi címet a telefon böngészőjében. A Kotisoitin OK csak a TCP-t igazolja. UDP-hez keressen eszközöket. A teszt nem módosít beállításokat.
Tűzfal → http://<PC IPv4>:49154/test

03   Lejátszás   /   Szünet   /   Leállítás
Engedélyezze az UPnP alkalmazásnak a zene és a helyi hálózat elérését. Válassza a Kotisoitin lejátszót, indítson helyi számot. Ugyanaz a telefon szolgálja ki HTTP-n a fájlt és kezeli a sort. Nincs tekerés. Szünetmentes váltáshoz azonos frekvencia és a következő szám előzetes küldése kell.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Hangeszköz   /   Alapértelmezett eszköz   /   Megosztott
Eszközváltás előtt állítsa le a zenét. Kezdje kis hangerővel. Megosztott módban a Windows módosíthatja a frekvenciát. Exclusive az eredeti sztereó frekvenciát kéri. Hiba esetén zárja be a többi lejátszót vagy használjon megosztott módot.

WASAPI Exclusive → 2 ch
⚠ Halkítsa le az erősítőt. A digitális szint újraindítás után is 100% marad. Folytatja?

Leállítás → Hangeszköz → WASAPI Exclusive → Igen → Lejátszás

05   Teszthang   /   Puffer   /   Kimaradások
440 Hz · 12 s · Megosztott
A csúszka a megosztott hangerőt állítja. A teszt telefon nélkül váltja fel a számot. A puffer másodperceket, a számlálók kiürülést és illesztőprogram-kimaradást jeleznek. Akadozó átvitelkor ellenőrizze a Wi-Fi-t.

06   Nyelv   /   Automatikus   /   Téma   /   Teljes képernyő
Az ablakban válasszon nyelvet és témát. Az automatikus mód a Windows nyelvét vagy az angolt használja. Az elemző a spektrumot mutatja. A borító, cím és idő a metaadatoktól függ. Dupla kattintás üres területen nagyít, bárhol visszaállít.

Téma → Zöld / Piros / Sárga
Spektrum (20 Hz – 20 kHz) / Ki
F11 → Teljes képernyő   •   Esc ↩

07   Elrejtés   /   Lejátszó megjelenítése   /   Kilépés   /   Indítás a Windowszal
Kis méretben a lejátszó az óránál van. Kattintással megnyílik, jobb gombbal vezérelhető és bezárható. Az X kilép. Az automatikus indítás felhasználói Windows-bejegyzést hoz létre. Áthelyezés vagy törlés előtt kapcsolja ki.

08   settings.json   /   Vianhaku.cmd   /   Súgó
A beállítások, helyi IP és eszköznév a programmappában vannak. Alaphelyzethez lépjen ki és nevezze át a settings.json fájlt. Csak az eredeti ZIP-et ossza meg. Hiba esetén futtassa a Vianhaku.cmd fájlt és ellenőrizze a fájlokat. Takarja ki a címeket és személyes útvonalakat.

Súgó → docs/readme_hu.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Lejátszás / Szünet
