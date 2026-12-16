Kotisoitin 3.1.1    •    Română
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Rețea
Conectează dispozitivul audio. Folosește aceeași rețea de acasă de încredere pe telefon și PC. Alege adresa IPv4 a PC-ului la cerere. Alte dispozitive din rețea pot controla redarea fără parolă.
Extrage întreaga arhivă ZIP într-un dosar cu drept de scriere și pornește Kotisoitin.exe.

02   Firewall   /   Verifică din nou
Securitate Windows → Firewall și protecție în rețea → Permite o aplicație → Modificare setări → Permite altă aplicație. Autorizează acest app\python.exe doar în rețele private. Lasă firewallul pornit. Nu redirecționa porturi în router.

Actualizează lista telefonului și selectează Kotisoitin. ✓ indică o cerere în ultimele 120 de secunde. Regula nu garantează accesul. Verifică profilul rețelei, calea și izolarea rețelei pentru oaspeți.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Verifică din nou
Deschide adresa de mai jos în browserul telefonului. Kotisoitin OK confirmă doar TCP. Pentru UDP caută dispozitive. Verificarea nu modifică setările.
Firewall → http://<PC IPv4>:49154/test

03   Redare   /   Pauză   /   Oprire
Permite aplicației UPnP acces la muzică și rețeaua locală. Alege Kotisoitin ca player și pornește o piesă locală. Același telefon oferă fișierul prin HTTP și gestionează coada. Fără derulare. Tranziția fără pauză cere frecvențe identice și trimiterea anticipată a piesei următoare.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Ieșire audio   /   Ieșire implicită   /   Partajat
Oprește redarea înainte de schimbarea ieșirii. Începe încet. Windows poate modifica frecvența în modul partajat. Exclusive cere frecvența originală stereo. La eroare închide alte playere sau folosește modul partajat.

WASAPI Exclusive → 2 ch
⚠ Redu volumul amplificatorului. Nivelul digital rămâne la 100% și după repornire. Continui?

Oprire → Ieșire audio → WASAPI Exclusive → Da → Redare

05   Ton de test   /   Memorie tampon   /   Întreruperi
440 Hz · 12 s · Partajat
Glisorul reglează volumul partajat. Testul înlocuiește piesa fără telefon. Memoria indică secunde, contoarele indică goliri și întreruperi ale driverului. Verifică Wi-Fi dacă fluxul se întrerupe.

06   Limbă   /   Automat   /   Temă   /   Ecran complet
Alege limba și tema în fereastră. Automat folosește limba Windows sau engleza. Analizorul arată spectrul. Coperta, titlul și progresul depind de metadate. Dublu clic pe spațiu liber pentru ecran complet și oriunde pentru revenire.

Temă → Verde / Roșu / Galben
Spectru (20 Hz – 20 kHz) / Oprit
F11 → Ecran complet   •   Esc ↩

07   Ascunde   /   Arată playerul   /   Ieșire   /   Pornire cu Windows
Minimizarea ascunde playerul lângă ceas. Clic pentru afișare, clic dreapta pentru control și ieșire. X închide. Pornirea automată adaugă o intrare Windows pentru utilizator. Dezactiveaz-o înainte de mutare sau ștergere.

08   settings.json   /   Vianhaku.cmd   /   Ajutor
Setările, IP-ul local și numele dispozitivului rămân în dosar. Pentru resetare ieși și redenumește settings.json. Distribuie doar arhiva ZIP originală. La eroare pornește Vianhaku.cmd și verifică fișierele. Ascunde adresele și căile personale.

Ajutor → docs/readme_ro.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Redare / Pauză
