# Kotisoitin
**by Wendigo & ChatGPT** · Windows 11 x64 · UPnP / DLNA

Play music from a phone through your PC’s sound card or USB DAC. Kotisoitin receives the stream on a trusted local network. Your phone controls the queue.

**[English manual](docs/readme_en.txt) · [Suomenkielinen käyttöohje](docs/readme_fi.txt) · [30 languages](docs/)**

## Listen
1. Download the Windows ZIP from **Releases** when available. Extract everything to a writable folder and run Kotisoitin.exe. The GitHub source archive requires a build.
2. Connect both devices to the same trusted network. Allow the extracted app/python.exe on private networks only. Keep the firewall enabled.
3. Choose an output in Kotisoitin. Start with low amplifier volume. In your phone’s UPnP app select Kotisoitin and play a local track.
4. If discovery fails, open Firewall and follow the phone test. TCP 49154 handles control. SSDP discovery uses UDP 1900.

FLAC, MP3, AAC, Ogg Vorbis and Opus · shared WASAPI or Exclusive at full level · cover art and spectrum · F11 / Esc · three themes · automatic language selection.

## Suomeksi
Pura Releases-osion Windows-paketti kirjoitettavaan kansioon ja avaa Kotisoitin.exe. Liitä puhelin ja tietokone samaan luotettuun kotiverkkoon. Valitse äänilaite ja pienennä vahvistimen äänenvoimakkuutta ennen Exclusive-tilaa. Valitse puhelimen UPnP-sovelluksessa toistolaitteeksi Kotisoitin. Palomuuri-painikkeesta löydät yhteystestin.

## Privacy and support
Local devices can control playback without a password. Avoid public networks and port forwarding. The player saves settings including local network and device information in settings.json. Optional launch at login uses the Windows Run key. Disable it before moving the folder. Never upload your used player folder. Remove names, IP addresses, media URLs and paths from issue reports.

## 3.1.1
Space toggles playback in the focused player, including fullscreen. The combined Windows Play/Pause key is registered during playback and pause if available. Stop releases the key. Previous and Next remain unassigned.

## 3.1.0
The LAN name now includes the Windows device name. A controller can provide direct HTTP or HTTPS audio and artwork links on standard public ports. The controller handles Qobuz sign-in. Direct playback depends on the controller supplying a playable URL and the service accepting it. No credential entry or Qobuz account is needed in Kotisoitin. Use only a trusted LAN. Devices here can tell your PC to fetch public media. Treat stream links as private.

## 3.0.2
The audio adapter uses an audio-only FFmpeg build for AAC, MP3, Opus and Vorbis. FLAC uses miniaudio. Cover images are passed to Qt. No PyAV or external video codecs are required.

## Build and contribute
First use Debian 13 (WSL is supported) with make, curl, xz-utils and gcc-mingw-w64-x86-64. In this directory run `sh build-audio.sh`. This verifies the FFmpeg source archive and generates build/audio/kotiaudio.dll. Keep that file and the tar.xz in place for packaging. Use the same checkout from Windows. Choose a short build path without spaces.

Use Windows 11 x64, Python 3.13 x64 with the py launcher, and Visual Studio Build Tools with Desktop development with C++. From x64 Developer PowerShell run `./build.ps1`. The script downloads embedded CPython and pinned binary wheels, compiles the launcher and creates a fresh ZIP in build/. This development build keeps full wheels and may be larger than the original release. Test it on Windows before distribution.

Open a pull request with a short explanation and test results. For language edits, update app/languages.json and the matching docs/readme file. Test playback, Help, firewall status, saved settings and fullscreen. Report bugs with Windows version, audio mode, file format and reproduction steps.

## License
Original Kotisoitin code and documentation are licensed under [GNU GPL version 3 only](LICENSE) (GPL-3.0-only). You can use, modify and redistribute the project under its terms. Preserve notices and provide corresponding source when distributing binaries. Third-party components retain their own licenses. See [component notices](LICENSES.txt). Check source distribution obligations for the exact Qt and FFmpeg binaries before publishing a bundled build.
