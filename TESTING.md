# Kotisoitin 3.0.2 release checks

Use a fresh writable folder on Windows 11 x64. Keep the original ZIP unchanged. Test on a trusted private network with the phone and PC on the same LAN.

1. Start Kotisoitin.exe without a system Python installation. Open Help. Switch languages, themes and audio output, quit and restart. Check that the selected values persist.
2. Open Firewall. Load the displayed test URL on the phone and refresh UPnP discovery. Verify TCP and UDP indicators separately. Scroll the dialog and check that it stays in place.
3. Start with low amplifier volume. Play a local FLAC, MP3 with a cover photo, raw AAC, AAC in M4A, Ogg Vorbis and Ogg Opus. Check both shared mode and WASAPI Exclusive where supported. Verify title, cover, pause, stop, spectrum, F11 and Esc.
4. Check sample-rate changes with supported stereo material. Compare switching between two same-rate tracks and switching between formats. Gapless transitions depend on the controller supplying the next track.
5. Exit and check that playback stops. Disable launch at login before deleting a test folder. Do not share settings.json.

## Binary checks
In the FFmpeg build folder inspect config_components.h. Only AAC, MP3FLOAT, VORBIS and OPUS decoders should have the value 1. No encoder should have the value 1. Inspect kotiaudio.dll with x86_64-w64-mingw32-objdump -p. There should be no dependencies on separate FFmpeg or video codec DLLs.

## Release attachments
Upload the clean Windows ZIP and the separate matching Qt source ZIP to the same GitHub release. Keep them available together. The Windows ZIP includes the FFmpeg source tarball. The GitHub tag must point to the matching Kotisoitin source, including the C adapter and build scripts.
