Kotisoitin 3.1.1    •    Italiano
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Rete
Collega prima il dispositivo audio. Usa la stessa rete domestica fidata sul telefono e sul PC. Se richiesto scegli l’IPv4 del PC. Gli altri dispositivi della rete possono controllare il lettore senza password.
Estrai tutto lo ZIP in una cartella scrivibile e avvia Kotisoitin.exe.

02   Firewall   /   Controlla di nuovo
Sicurezza di Windows → Firewall e protezione rete → Consenti app tramite firewall → Modifica impostazioni → Consenti un’altra app. Autorizza questo app\python.exe solo sulle reti private. Tieni attivo il firewall. Non inoltrare porte sul router.

Aggiorna i dispositivi sul telefono e scegli Kotisoitin. ✓ indica una richiesta negli ultimi 120 secondi. Una regola non garantisce l’accesso. Controlla profilo di rete, percorso e isolamento della rete ospiti.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Controlla di nuovo
Apri l’indirizzo sotto nel browser del telefono. Kotisoitin OK conferma solo TCP. Per UDP cerca dispositivi. Il test non cambia le impostazioni.
Firewall → http://<PC IPv4>:49154/test

03   Riproduci   /   Pausa   /   Ferma
Consenti all’app UPnP di accedere alla musica e alla rete locale. Seleziona Kotisoitin come lettore e avvia un brano locale. Lo stesso telefono fornisce il file via HTTP e gestisce la coda. Nessuna ricerca temporale. Per evitare pause servono frequenze uguali e invio anticipato del brano successivo.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Uscita audio   /   Uscita predefinita   /   Condiviso
Ferma la riproduzione prima di cambiare uscita. Inizia a basso volume. Windows può ricampionare in modalità condivisa. Exclusive richiede la frequenza originale in stereo. In caso di errore chiudi gli altri lettori o usa la modalità condivisa.

WASAPI Exclusive → 2 ch
⚠ Abbassa il volume dell’amplificatore. Il livello digitale resta al 100% anche dopo il riavvio. Continuare?

Ferma → Uscita audio → WASAPI Exclusive → Sì → Riproduci

05   Tono di prova   /   Buffer   /   Interruzioni
440 Hz · 12 s · Condiviso
Il cursore regola il volume condiviso. Il test sostituisce il brano senza telefono. Il buffer indica i secondi disponibili, i contatori mostrano svuotamenti e interruzioni del driver. Verifica il Wi-Fi se si interrompe solo lo streaming.

06   Lingua   /   Automatica   /   Tema   /   Schermo intero
Scegli lingua e tema nella finestra. Automatico segue Windows e usa l’inglese come alternativa. L’analizzatore mostra lo spettro. Copertina, titolo e avanzamento dipendono dai metadati. Doppio clic sullo spazio vuoto per ingrandire e ovunque per tornare.

Tema → Verde / Rosso / Giallo
Spettro (20 Hz – 20 kHz) / Disattivato
F11 → Schermo intero   •   Esc ↩

07   Nascondi   /   Mostra lettore   /   Esci   /   Avvia con Windows
Riduci a icona per nascondere il lettore vicino all’orologio. Clic per riaprire, clic destro per controllare e uscire. X chiude. L’avvio automatico crea una voce Windows per l’utente. Disattivalo prima di spostare o eliminare la cartella.

08   settings.json   /   Vianhaku.cmd   /   Guida
Impostazioni, IP locale e dispositivo restano nella cartella. Per ripristinare esci e rinomina settings.json. Condividi solo lo ZIP originale. Se non parte, esegui Vianhaku.cmd e verifica i file. Oscura indirizzi e percorsi personali prima di condividere errori.

Guida → docs/readme_it.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Riproduci / Pausa
