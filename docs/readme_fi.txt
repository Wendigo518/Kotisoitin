Kotisoitin 3.1.1    •    Suomi
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Verkko
Kytke äänilaite ennen käynnistystä. Liitä puhelin ja PC samaan luotettuun kotiverkkoon. Valitse tarvittaessa PC:n IPv4-osoite. Muut lähiverkon laitteet voivat ohjata soitinta ilman salasanaa.
Pura koko ZIP kirjoitettavaan kansioon ja käynnistä Kotisoitin.exe.

02   Palomuuri   /   Tarkista uudelleen
Avaa Windowsin suojaus → Palomuuri ja verkon suojaus → Salli sovellus palomuurin läpi → Muuta asetuksia → Salli toinen sovellus. Valitse tämän kansion app\python.exe vain yksityiselle verkolle. Pidä palomuuri päällä. Älä tee reitittimeen porttiohjauksia.

Päivitä puhelimen laitehaku ja valitse Kotisoitin. ✓ tarkoittaa saapunutta pyyntöä viimeisen 120 sekunnin aikana. Sääntö ei todista yhteyttä. Jos yhteys puuttuu, tarkista verkkoprofiili, sovelluspolku ja vierasverkon laite-eristys.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Palomuuri → Tarkista uudelleen
Avaa alla oleva osoite puhelimen selaimessa. Kotisoitin OK vahvistaa vain TCP-yhteyden. UDP edellyttää laitehakua. Tarkistus ei muuta asetuksia.
Palomuuri → http://<PC IPv4>:49154/test

03   Toista   /   Tauko   /   Pysäytä
Anna puhelimen UPnP-sovellukselle pääsy musiikkiin ja lähiverkkoon. Valitse Kotisoitin toistolaitteeksi ja käynnistä puhelimen paikallinen kappale. Puhelin voi myös välittää palvelun antaman linkin tietokoneelle. Kelausta ei tueta. Tauoton vaihto edellyttää samaa taajuutta ja seuraavan kappaleen ennakkolähetystä.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Äänilaite   /   Oletuslaite   /   Jaettu
Pysäytä ennen laitteen vaihtoa. Aloita pienellä tasolla. Windows voi muuntaa taajuutta jaetussa tilassa. Exclusive käyttää lähdetaajuutta stereona. Jos laite on varattu tai taajuus ei käy, sulje muut soittimet tai käytä jaettua tilaa.

WASAPI Exclusive → 2 ch
⚠ Pienennä vahvistimen äänenvoimakkuutta. Digitaalinen taso lukitaan 100 prosenttiin myös seuraavilla käynnistyskerroilla. Jatketaanko?

Pysäytä → Äänilaite → WASAPI Exclusive → Kyllä → Toista

05   Testiääni   /   Puskuri   /   Äänikatkot
440 Hz · 12 s · Jaettu
Liukusäädin säätää jaetun tilan tasoa. Testiääni korvaa kappaleen ilman puhelinta. Puskuri näyttää jäljellä olevat sekunnit, laskurit puskurin tyhjenemiset ja ajurin äänikatkot. Tarkista Wi-Fi, jos vain suoratoisto katkeilee.

06   Kieli   /   Automaattinen   /   Teema   /   Koko näyttö
Valitse kieli ja teema ikkunassa. Automaattinen seuraa Windowsia, varakieli on englanti. Analysaattori näyttää spektrin. Kansi, nimi ja aikapalkki perustuvat saatavilla oleviin tietoihin. Kaksoisnapsauta tyhjää tilaa ja palaa kaksoisnapsauttamalla mitä tahansa kohtaa.

Teema → Vihreä / Punainen / Keltainen
Analysaattori (20 Hz – 20 kHz) / Pois
F11 → Koko näyttö   •   Esc ↩

07   Piilota   /   Näytä soitin   /   Lopeta   /   Käynnistä Windowsin mukana
Pienennys piilottaa soittimen kellon viereen. Napsauta kuvaketta avataksesi tai napsauta oikealla ohjataksesi toistoa ja lopettaaksesi. X sulkee. Valinnainen automaattikäynnistys lisää Windowsiin käyttäjäkohtaisen merkinnän. Poista valinta ennen siirtoa tai poistoa.

08   settings.json   /   Vianhaku.cmd   /   Ohje
Asetukset, paikallinen IP ja laitteen nimi tallentuvat ohjelmakansioon. Nollaa sulkemalla ja nimeämällä settings.json uudelleen. Jaa vain alkuperäinen ZIP. Jos käynnistys epäonnistuu, avaa Vianhaku.cmd ja tarkista tiedostot. Peitä osoitteet ja käyttäjäpolut ennen virheilmoituksen jakamista.

Ohje → docs/readme_fi.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   Kotisoitin - TIETOKONEEN NIMI
Windowsin laitenimi näkyy lähiverkossa. Käytä soitinta vain luotetussa verkossa. Verkon muut laitteet voivat pyytää soitinta hakemaan musiikkia ja kansikuvia internetistä. Jos nimi ei vaihdu, päivitä laitehaku tai käynnistä puhelinsovellus uudelleen.

Kirjaudu Qobuziin mconnectissa tai BubbleUPnP:ssä. Valitse oikea Kotisoitin ja käynnistä uusi kappale ilman välityspalvelinta. Soitin voi avata suoran julkisen HTTP- tai HTTPS-linkin. Kirjautumista vaativa tai vanhentunut osoite voi edellyttää uutta toistopyyntöä tai puhelimen välitystoimintoa. Kansikuva tarvitaan musiikkitiedostossa tai ohjaimen lähettämänä linkkinä. Älä julkaise toisto-osoitteita.

Välilyönti vaihtaa toiston ja tauon välillä aktiivisessa ikkunassa ja koko näytöllä. Play/Pause-medianäppäin toimii myös taustalla toiston ja tauon aikana, jos Windows sallii sen varaamisen.
