Kotisoitin 3.1.1    •    English
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Network
Connect the audio device first. Put the phone and PC on the same trusted home network. Choose the PC’s IPv4 address if prompted. Other devices on the network can control playback without a password.
Extract the entire ZIP to a writable folder and run Kotisoitin.exe.

02   Firewall   /   Check again
Open Windows Security → Firewall & network protection → Allow an app through firewall → Change settings → Allow another app. Select this copy of app\python.exe for private networks only. Keep the firewall on. Do not forward router ports.

Refresh discovery on the phone and select Kotisoitin. ✓ indicates a request in the last 120 seconds. A rule alone cannot confirm access. Check the network profile, app path and guest Wi-Fi isolation if unreachable.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Check again
Open the address below in the phone browser. Kotisoitin OK confirms TCP only. UDP requires device discovery. The check changes no settings.
Firewall → http://<PC IPv4>:49154/test

03   Play   /   Pause   /   Stop
Grant your phone’s UPnP app music and local network access. Select Kotisoitin as renderer and play a local track. The same phone serves the file over HTTP and manages the queue. No seeking. Gapless transitions need matching rates and advance delivery of the next track.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Audio device   /   Default device   /   Shared
Stop before switching devices. Start quietly. Windows may resample in shared mode. Exclusive requests the source rate in stereo. If busy or unsupported, close other players or use shared mode.

WASAPI Exclusive → 2 ch
⚠ Turn down the amplifier. Digital output will be fixed at 100% even after restarting. Continue?

Stop → Audio device → WASAPI Exclusive → Yes → Play

05   Test tone   /   Buffer   /   Audio drops
440 Hz · 12 s · Shared
The slider sets shared volume. The test tone replaces the track without using the phone. Buffer shows seconds remaining. Counters show buffer starvation and driver dropouts. Check Wi-Fi if only streaming breaks up.

06   Language   /   Automatic   /   Theme   /   Full screen
Choose language and theme in the window. Automatic follows Windows with English fallback. The analyser shows the spectrum. Cover, title and timeline depend on metadata. Double-click empty space to enter full screen and anywhere to return.

Theme → Green / Red / Yellow
Spectrum (20 Hz – 20 kHz) / Off
F11 → Full screen   •   Esc ↩

07   Hide   /   Show player   /   Quit   /   Start with Windows
Minimising hides the player near the clock. Click its icon to restore or right-click for playback and exit. X quits. Optional startup adds a Windows entry for this user. Disable it before moving or deleting the folder.

08   settings.json   /   Vianhaku.cmd   /   Help
Settings, local IP and device name stay in the app folder. To reset, exit and rename settings.json. Share only the original ZIP. If startup fails, run Vianhaku.cmd and check the files. Redact addresses and user paths before sharing errors.

Help → docs/readme_en.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   Kotisoitin - WINDOWS DEVICE NAME
The PC name is visible on the LAN. Use only a trusted network. Local controllers can ask this PC to fetch public music and artwork URLs. Refresh discovery after an upgrade.

Sign in to Qobuz in mconnect or BubbleUPnP. Select your PC and start a fresh track with proxying disabled. Direct playback needs a valid public HTTP or HTTPS media link. If the service requires additional authentication or the link has expired, try a fresh track or enable the phone proxy. Artwork needs an embedded picture or an image link from the controller. Never share stream URLs.

Space toggles play and pause in the active player window and in fullscreen. The Play/Pause media key also works in the background during playback or pause if Windows allows registration.
