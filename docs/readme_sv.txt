Kotisoitin 3.1.1    •    Svenska
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Nätverk
Anslut ljudenheten först. Använd samma betrodda hemnät för telefon och dator. Välj datorns IPv4-adress vid behov. Andra enheter i nätet kan styra utan lösenord.
Packa upp hela ZIP-filen i en skrivbar mapp och kör Kotisoitin.exe.

02   Brandvägg   /   Kontrollera igen
Öppna Windows-säkerhet → Brandvägg och nätverksskydd → Tillåt en app → Ändra inställningar → Tillåt en annan app. Tillåt denna app\python.exe endast i privata nät. Behåll brandväggen på. Vidarebefordra inga portar i routern.

Uppdatera enhetslistan i telefonen och välj Kotisoitin. ✓ visar en begäran under de senaste 120 sekunderna. Regeln garanterar inte kontakt. Kontrollera nätprofil, sökväg och isolering i gästnät.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Brandvägg → Kontrollera igen
Öppna adressen nedan i telefonens webbläsare. Kotisoitin OK bekräftar endast TCP. UDP kräver enhetssökning. Inga inställningar ändras.
Brandvägg → http://<PC IPv4>:49154/test

03   Spela   /   Pausa   /   Stoppa
Ge telefonens UPnP-app tillgång till musik och lokalt nät. Välj Kotisoitin som spelare och spela ett lokalt spår. Samma telefon delar filen via HTTP och styr kön. Ingen spolning. Sömlösa byten kräver samma frekvens och nästa spår i förväg.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Ljudenhet   /   Standardenhet   /   Delat
Stoppa före enhetsbyte. Börja med låg volym. Windows kan ändra frekvensen i delat läge. Exclusive begär källans frekvens i stereo. Stäng andra spelare eller välj delat läge vid fel.

WASAPI Exclusive → 2 ch
⚠ Sänk förstärkarens volym. Digital nivå låses till 100 % även efter omstart. Fortsätta?

Stoppa → Ljudenhet → WASAPI Exclusive → Ja → Spela

05   Testton   /   Buffert   /   Ljudavbrott
440 Hz · 12 s · Delat
Reglaget styr delad volym. Testtonen ersätter spåret utan telefon. Bufferten visar sekunder, räknarna tom buffert och ljudavbrott i drivrutinen. Kontrollera Wi-Fi vid strömningsproblem.

06   Språk   /   Automatiskt   /   Tema   /   Helskärm
Välj språk och tema i fönstret. Automatiskt följer Windows med engelska som reserv. Analysatorn visar spektrum. Omslag, titel och tidslinje beror på metadata. Dubbelklicka på tom yta för helskärm och var som helst för att återgå.

Tema → Grön / Röd / Gul
Spektrum (20 Hz – 20 kHz) / Av
F11 → Helskärm   •   Esc ↩

07   Dölj   /   Visa spelaren   /   Avsluta   /   Starta med Windows
Minimering döljer spelaren vid klockan. Klicka för att visa, högerklicka för styrning och avslut. X avslutar. Autostart lägger till en Windows-post för användaren. Stäng av före flytt eller borttagning.

08   settings.json   /   Vianhaku.cmd   /   Hjälp
Inställningar, lokal IP och enhetsnamn sparas i programmappen. Avsluta och byt namn på settings.json för att återställa. Dela endast originalarkivet. Vid startfel kör Vianhaku.cmd och kontrollera filerna. Dölj adresser och användarsökvägar innan du delar fel.

Hjälp → docs/readme_sv.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Spela / Pausa
