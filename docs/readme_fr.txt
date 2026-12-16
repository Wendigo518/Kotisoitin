Kotisoitin 3.1.1    •    Français
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Réseau
Branchez la sortie audio. Reliez téléphone et PC au même réseau domestique de confiance. Choisissez si besoin l’adresse IPv4 du PC. Les autres appareils du réseau peuvent commander la lecture sans mot de passe.
Extrayez tout le ZIP dans un dossier accessible en écriture et lancez Kotisoitin.exe.

02   Pare-feu   /   Revérifier
Sécurité Windows → Pare-feu et protection réseau → Autoriser une application → Modifier les paramètres → Autoriser une autre application. Autorisez ce fichier app\python.exe uniquement sur les réseaux privés. Gardez le pare-feu actif. Ne redirigez aucun port du routeur.

Actualisez les appareils du téléphone et sélectionnez Kotisoitin. ✓ indique une requête dans les 120 dernières secondes. Une règle ne garantit pas la connexion. Vérifiez le profil réseau, le chemin du fichier et l’isolation du réseau invité.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Pare-feu → Revérifier
Ouvrez l’adresse ci-dessous dans le navigateur du téléphone. Kotisoitin OK confirme uniquement TCP. Lancez la recherche des appareils pour UDP. Aucun réglage ne change.
Pare-feu → http://<PC IPv4>:49154/test

03   Lire   /   Pause   /   Arrêter
Autorisez l’application UPnP à accéder à la musique et au réseau local. Choisissez Kotisoitin comme lecteur et lancez un morceau local. Le même téléphone fournit le fichier par HTTP et gère la file. Pas de recherche temporelle. La lecture sans blanc nécessite une fréquence identique et le morceau suivant annoncé à l’avance.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Sortie audio   /   Sortie par défaut   /   Partagé
Arrêtez avant de changer de sortie. Commencez à bas volume. Windows peut rééchantillonner en mode partagé. Exclusive demande la fréquence d’origine en stéréo. En cas d’échec, fermez les autres lecteurs ou passez en mode partagé.

WASAPI Exclusive → 2 ch
⚠ Baissez le volume de l’amplificateur. Le niveau numérique reste fixé à 100 % même après redémarrage. Continuer ?

Arrêter → Sortie audio → WASAPI Exclusive → Oui → Lire

05   Son de test   /   Tampon   /   Coupures
440 Hz · 12 s · Partagé
Le curseur règle le volume partagé. Le test remplace le morceau sans utiliser le téléphone. Le tampon indique les secondes disponibles. Les compteurs signalent les épuisements du tampon et les coupures du pilote. Vérifiez le Wi-Fi si le flux saute.

06   Langue   /   Automatique   /   Thème   /   Plein écran
Choisissez la langue et le thème dans la fenêtre. Le mode automatique suit Windows, sinon l’anglais. L’analyseur affiche le spectre. Pochette, titre et progression dépendent des métadonnées. Double-cliquez sur une zone vide pour le plein écran et n’importe où pour revenir.

Thème → Vert / Rouge / Jaune
Spectre (20 Hz – 20 kHz) / Désactivé
F11 → Plein écran   •   Esc ↩

07   Masquer   /   Afficher le lecteur   /   Quitter   /   Démarrer avec Windows
Réduire masque le lecteur près de l’horloge. Cliquez pour le restaurer, clic droit pour commander ou quitter. X ferme le lecteur. Le démarrage automatique crée une entrée Windows pour cet utilisateur. Désactivez-la avant déplacement ou suppression.

08   settings.json   /   Vianhaku.cmd   /   Aide
Paramètres, IP locale et nom du périphérique restent dans le dossier. Pour réinitialiser, quittez et renommez settings.json. Partagez uniquement le ZIP original. En cas d’échec, lancez Vianhaku.cmd et vérifiez les fichiers. Masquez adresses et chemins personnels avant tout partage.

Aide → docs/readme_fr.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Lire / Pause
