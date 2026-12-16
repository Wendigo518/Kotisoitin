Kotisoitin 3.1.1    •    Español
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Red
Conecta primero el dispositivo de audio. Usa la misma red doméstica de confianza en el teléfono y el PC. Elige la IPv4 del PC si se solicita. Otros equipos de la red pueden controlar la reproducción sin contraseña.
Extrae todo el ZIP en una carpeta con permiso de escritura y ejecuta Kotisoitin.exe.

02   Cortafuegos   /   Volver a comprobar
Seguridad de Windows → Firewall y protección de red → Permitir una aplicación → Cambiar configuración → Permitir otra aplicación. Autoriza este app\python.exe solo en redes privadas. Mantén activo el cortafuegos. No redirijas puertos del router.

Actualiza la lista del teléfono y elige Kotisoitin. ✓ indica una solicitud en los últimos 120 segundos. Una regla no garantiza el acceso. Revisa el perfil de red, la ruta y el aislamiento de invitados.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Cortafuegos → Volver a comprobar
Abre la dirección de abajo en el navegador del teléfono. Kotisoitin OK confirma solo TCP. Para UDP busca dispositivos. La prueba no cambia ajustes.
Cortafuegos → http://<PC IPv4>:49154/test

03   Reproducir   /   Pausa   /   Detener
Da a la aplicación UPnP acceso a la música y la red local. Elige Kotisoitin como reproductor e inicia una pista local. El mismo teléfono sirve el archivo por HTTP y controla la cola. No se puede adelantar. La reproducción sin pausas requiere igual frecuencia y el envío anticipado de la siguiente pista.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Salida de audio   /   Salida predeterminada   /   Compartido
Detén la reproducción antes de cambiar de salida. Empieza con volumen bajo. Windows puede remuestrear en modo compartido. Exclusive solicita la frecuencia original en estéreo. Si falla, cierra otros reproductores o usa el modo compartido.

WASAPI Exclusive → 2 ch
⚠ Baja el volumen del amplificador. El nivel digital quedará fijo al 100 % incluso al reiniciar. ¿Continuar?

Detener → Salida de audio → WASAPI Exclusive → Sí → Reproducir

05   Tono de prueba   /   Búfer   /   Cortes
440 Hz · 12 s · Compartido
El deslizador regula el volumen compartido. El tono sustituye la pista sin usar el teléfono. El búfer indica segundos, los contadores muestran vaciados y cortes del controlador. Comprueba el Wi-Fi si solo falla la transmisión.

06   Idioma   /   Automático   /   Tema   /   Pantalla completa
Elige idioma y tema en la ventana. Automático sigue a Windows y usa inglés como alternativa. El analizador muestra el espectro. Portada, título y progreso dependen de los metadatos. Haz doble clic en una zona vacía para ampliar y en cualquier punto para volver.

Tema → Verde / Rojo / Amarillo
Espectro (20 Hz – 20 kHz) / Desactivado
F11 → Pantalla completa   •   Esc ↩

07   Ocultar   /   Mostrar reproductor   /   Salir   /   Iniciar con Windows
Al minimizar, el reproductor se oculta junto al reloj. Haz clic para abrirlo o clic derecho para controlarlo y salir. X cierra. El inicio automático añade una entrada de Windows para el usuario. Desactívalo antes de mover o borrar la carpeta.

08   settings.json   /   Vianhaku.cmd   /   Ayuda
Ajustes, IP local y dispositivo se guardan en la carpeta. Para restablecer, sal y cambia el nombre de settings.json. Comparte solo el ZIP original. Si no arranca, ejecuta Vianhaku.cmd y revisa los archivos. Oculta direcciones y rutas personales al compartir errores.

Ayuda → docs/readme_es.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Reproducir / Pausa
