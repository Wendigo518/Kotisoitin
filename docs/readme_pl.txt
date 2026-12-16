Kotisoitin 3.1.1    •    Polski
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Sieć
Podłącz urządzenie audio. Połącz telefon i komputer z tą samą zaufaną siecią domową. W razie potrzeby wybierz IPv4 komputera. Inne urządzenia w sieci mogą sterować bez hasła.
Rozpakuj cały ZIP do folderu z prawem zapisu i uruchom Kotisoitin.exe.

02   Zapora   /   Sprawdź ponownie
Zabezpieczenia Windows → Zapora i ochrona sieci → Zezwalaj aplikacji → Zmień ustawienia → Zezwalaj na inną aplikację. Zezwól na ten plik app\python.exe tylko w sieci prywatnej. Nie wyłączaj zapory i nie przekierowuj portów routera.

Odśwież listę w telefonie i wybierz Kotisoitin. ✓ oznacza żądanie z ostatnich 120 sekund. Reguła nie gwarantuje połączenia. Sprawdź profil sieci, ścieżkę i izolację sieci gościnnej.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Zapora → Sprawdź ponownie
Otwórz poniższy adres w przeglądarce telefonu. Kotisoitin OK potwierdza tylko TCP. Dla UDP wyszukaj urządzenia. Test nie zmienia ustawień.
Zapora → http://<PC IPv4>:49154/test

03   Odtwórz   /   Pauza   /   Zatrzymaj
Daj aplikacji UPnP dostęp do muzyki i sieci lokalnej. Wybierz Kotisoitin jako odtwarzacz i włącz lokalny utwór. Ten sam telefon udostępnia plik przez HTTP i steruje kolejką. Bez przewijania. Płynne przejście wymaga tej samej częstotliwości i wcześniejszego przesłania kolejnego utworu.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Wyjście audio   /   Domyślne wyjście   /   Współdzielony
Zatrzymaj przed zmianą urządzenia. Zacznij cicho. Windows może zmienić częstotliwość w trybie współdzielonym. Exclusive żąda źródłowej częstotliwości stereo. Przy błędzie zamknij inne odtwarzacze lub wybierz tryb współdzielony.

WASAPI Exclusive → 2 ch
⚠ Ścisz wzmacniacz. Poziom cyfrowy pozostanie na 100% także po ponownym uruchomieniu. Kontynuować?

Zatrzymaj → Wyjście audio → WASAPI Exclusive → Tak → Odtwórz

05   Sygnał testowy   /   Bufor   /   Przerwy
440 Hz · 12 s · Współdzielony
Suwak reguluje głośność współdzieloną. Test zastępuje utwór bez telefonu. Bufor podaje sekundy, liczniki pokazują opróżnienia i przerwy sterownika. Przy problemach ze strumieniem sprawdź Wi-Fi.

06   Język   /   Automatycznie   /   Motyw   /   Pełny ekran
Wybierz język i motyw w oknie. Automatycznie używany jest język Windows lub angielski. Analizator pokazuje widmo. Okładka, tytuł i pasek czasu zależą od metadanych. Kliknij dwukrotnie puste miejsce, aby powiększyć, i dowolne miejsce, aby wrócić.

Motyw → Zielony / Czerwony / Żółty
Widmo (20 Hz – 20 kHz) / Wył.
F11 → Pełny ekran   •   Esc ↩

07   Ukryj   /   Pokaż odtwarzacz   /   Zakończ   /   Uruchamiaj z Windows
Minimalizacja ukrywa odtwarzacz obok zegara. Kliknięcie przywraca, prawy przycisk pozwala sterować i zakończyć. X zamyka. Autostart dodaje wpis użytkownika Windows. Wyłącz przed przeniesieniem lub usunięciem.

08   settings.json   /   Vianhaku.cmd   /   Pomoc
Ustawienia, lokalny IP i nazwa urządzenia są w folderze programu. Aby przywrócić ustawienia, zakończ i zmień nazwę settings.json. Udostępniaj tylko oryginalny ZIP. Przy błędach uruchom Vianhaku.cmd i sprawdź pliki. Ukryj adresy i ścieżki użytkownika.

Pomoc → docs/readme_pl.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Odtwórz / Pauza
