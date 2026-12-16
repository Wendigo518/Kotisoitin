Kotisoitin 3.1.1    •    Português
by Wendigo & ChatGPT
Windows 11 x64    |    UPnP / DLNA    |    USB DAC / WASAPI

01   Kotisoitin.exe   /   Rede
Ligue o dispositivo de áudio. Use a mesma rede doméstica de confiança no PC e no telemóvel. Se necessário, escolha o IPv4 do PC. Outros dispositivos na rede podem controlar a reprodução sem palavra-passe.
Extraia todo o ZIP para uma pasta com permissão de escrita e execute Kotisoitin.exe.

02   Firewall   /   Verificar novamente
Segurança do Windows → Firewall e proteção de rede → Permitir uma aplicação → Alterar definições → Permitir outra aplicação. Autorize este app\python.exe apenas em redes privadas. Mantenha a firewall ativa. Não encaminhe portas do router.

Atualize a lista no telemóvel e escolha Kotisoitin. ✓ indica um pedido nos últimos 120 segundos. Uma regra não garante acesso. Verifique o perfil de rede, o caminho e o isolamento da rede de convidados.

SSDP → UDP 1900   •   UPnP → TCP 49154   •   app\python.exe

Firewall → Verificar novamente
Abra o endereço abaixo no navegador do telemóvel. Kotisoitin OK confirma apenas TCP. Para UDP procure dispositivos. O teste não altera definições.
Firewall → http://<PC IPv4>:49154/test

03   Reproduzir   /   Pausa   /   Parar
Dê à aplicação UPnP acesso à música e à rede local. Selecione Kotisoitin como leitor e reproduza uma faixa local. O mesmo telemóvel fornece o ficheiro por HTTP e gere a fila. Sem avanço manual. A reprodução contínua exige frequência igual e envio prévio da faixa seguinte.

FLAC ≤ 24 bit   •   MP3   •   AAC / ADTS   •   AAC / M4A ≤ 512 MB
Ogg Vorbis   •   Ogg Opus (48 kHz)   •   1–2 ch   •   DRM ✗   •   ALAC ✗
UPnP → Kotisoitin → ▶   /   SetNextAVTransportURI

04   Saída de áudio   /   Saída predefinida   /   Partilhado
Pare antes de mudar de saída. Comece com volume baixo. O Windows pode reamostrar no modo partilhado. Exclusive pede a frequência original em estéreo. Em caso de erro, feche outros leitores ou use o modo partilhado.

WASAPI Exclusive → 2 ch
⚠ Baixe o volume do amplificador. O nível digital fica fixo em 100% mesmo após reiniciar. Continuar?

Parar → Saída de áudio → WASAPI Exclusive → Sim → Reproduzir

05   Som de teste   /   Memória intermédia   /   Cortes
440 Hz · 12 s · Partilhado
O controlo deslizante ajusta o volume partilhado. O teste substitui a faixa sem usar o telefone. A memória indica segundos e os contadores mostram esvaziamentos e cortes do controlador. Verifique o Wi-Fi se houver falhas na transmissão.

06   Idioma   /   Automático   /   Tema   /   Ecrã inteiro
Escolha idioma e tema na janela. Automático segue o Windows e recorre ao inglês. O analisador mostra o espectro. Capa, título e progresso dependem dos metadados. Faça duplo clique no espaço vazio para ampliar e em qualquer ponto para voltar.

Tema → Verde / Vermelho / Amarelo
Espectro (20 Hz – 20 kHz) / Desligado
F11 → Ecrã inteiro   •   Esc ↩

07   Ocultar   /   Mostrar leitor   /   Sair   /   Iniciar com o Windows
Minimizar oculta o leitor junto ao relógio. Clique para restaurar ou use o botão direito para controlar e sair. X fecha. O arranque automático cria uma entrada do Windows para o utilizador. Desative antes de mover ou apagar.

08   settings.json   /   Vianhaku.cmd   /   Ajuda
Definições, IP local e dispositivo ficam na pasta. Para repor, saia e mude o nome de settings.json. Partilhe apenas o ZIP original. Se falhar, execute Vianhaku.cmd e verifique os ficheiros. Oculte endereços e caminhos pessoais antes de partilhar erros.

Ajuda → docs/readme_pt.txt
© / LGPL / BSD / MIT → LICENSES.txt

09   UPnP → Kotisoitin - <Windows PC>
Qobuz → mconnect / BubbleUPnP → Kotisoitin
HTTP (80) / HTTPS (443)   •   JPEG / PNG / WebP

␣  /  ⏯   →   Reproduzir / Pausa
