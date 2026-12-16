Kotisoitin 3.1.1    •    Malti
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Netwerk
Qabbad l-apparat tal-awdjo. Uża l-istess netwerk tad-dar affidabbli fuq it-telefon u l-PC. Agħżel l-IPv4 tal-PC jekk mitlub. Apparati oħra fuq in-netwerk jistgħu jikkontrollaw il-plejer mingħajr password.
Oħroġ il-ZIP kollu f’fowlder li tista’ tikteb fih u ħaddem Kotisoitin.exe.

02   Firewall   /   Erġa’ ċċekkja
Sigurtà ta’ Windows → Firewall u protezzjoni tan-netwerk → Ħalli app → Ibdel is-settings → Ħalli app oħra. Ħalli dan l-app\python.exe biss fuq netwerks privati. Żomm il-firewall mixgħul. Tgħaddix portijiet mir-router.

Aġġorna l-lista tat-telefon u agħżel Kotisoitin. ✓ jindika talba fl-aħħar 120 sekonda. Regola ma tiggarantix konnessjoni. Iċċekkja l-profil tan-netwerk, il-mogħdija u l-iżolament tal-mistednin.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Erġa’ ċċekkja
Iftaħ l-indirizz ta’ taħt fil-brawżer tat-telefon. Kotisoitin OK jikkonferma TCP biss. Għal UDP fittex l-apparati. Il-verifika ma tbiddel ebda setting.
Firewall → http://<PC IPv4>:49154/test

03   Doqq   /   Pawża   /   Waqqaf
Agħti lill-app UPnP aċċess għall-mużika u n-netwerk lokali. Agħżel Kotisoitin u doqq kanzunetta lokali. L-istess telefon jipprovdi l-fajl permezz ta’ HTTP u jmexxi l-kju. Ma tistax taqbeż ġewwa l-kanzunetta. Biex tevita pawżi trid l-istess frekwenza u l-kanzunetta li jmiss minn qabel.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Apparat tal-awdjo   /   Apparat predefinit   /   Kondiviż
Waqqaf qabel tibdel l-apparat. Ibda b’volum baxx. Windows jista’ jibdel il-frekwenza fil-modalità kondiviża. Exclusive jitlob il-frekwenza stereo oriġinali. Jekk ifalli agħlaq plejers oħra jew uża l-modalità kondiviża.

WASAPI Exclusive → 2 ch
⚠ Baxxi l-volum tal-amplifikatur. Il-livell diġitali jibqa’ 100% anki wara li terġa’ tibda. Tkompli?

Waqqaf → Apparat tal-awdjo → WASAPI Exclusive → Iva → Doqq

05   Ton ta’ prova   /   Bafer   /   Interruzzjonijiet
440 Hz · 12 s · Kondiviż
Is-slajder jirregola l-volum kondiviż. It-test jieħu post il-kanzunetta mingħajr telefon. Il-bafer juri sekondi, il-kontaturi juru tbattil u interruzzjonijiet tas-sewwieq. Iċċekkja l-Wi-Fi jekk jinqata’ l-istrim.

06   Lingwa   /   Awtomatiku   /   Tema   /   Skrin sħiħ
Agħżel il-lingwa u t-tema fit-tieqa. L-għażla awtomatika ssegwi Windows jew tuża l-Ingliż. L-analizzatur juri l-ispettru. Il-qoxra, it-titlu u l-ħin jiddependu fuq il-metadejta. Ikklikkja darbtejn fi spazju vojt għal skrin sħiħ u kullimkien biex terġa’ lura.

Tema → Aħdar / Aħmar / Isfar
Spettru (20 Hz – 20 kHz) / Mitfi
F11 → Skrin sħiħ   •   Esc ↩

07   Aħbi   /   Uri l-plejer   /   Oħroġ   /   Ibda ma’ Windows
Meta timminimizza, il-plejer jinħeba ħdejn l-arloġġ. Ikklikkja biex turih, bil-lemin biex tikkontrolla jew toħroġ. X jagħlaq. Il-bidu awtomatiku jżid entrata tal-utent fil-Windows. Itfih qabel tmexxi jew tħassar.

08   settings.json   /   Vianhaku.cmd   /   Għajnuna
Is-settings, l-IP lokali u l-isem tal-apparat jibqgħu fil-fowlder. Biex tirrisettja, oħroġ u semmi settings.json mill-ġdid. Aqsam il-ZIP oriġinali biss. Jekk ma jibdiex ħaddem Vianhaku.cmd u ċċekkja l-fajls. Aħbi indirizzi u mogħdijiet personali.

Għajnuna → docs/readme_mt.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Doqq / Pawża
