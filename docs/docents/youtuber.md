# 5 · Com un youtuber professional

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    El que fa professional un vídeo no és l'editor. És, en aquest ordre: **una bona idea, un bon guió, bon so i treure tot el que sobra**.
    L'editor és el quart pas de sis. **Els programes d'aquesta pàgina no s'han provat aquí**, i els consells sense enllaç són nostres.

<figure markdown="span">
  ![Sis passos: idea, guió, gravar, muntar, portada i publicar. No canvia mai: cap dada d'alumnes, cada ordre provada i dir que hi ha IA](../assets/com-un-youtuber.svg){ width="800" }
</figure>

## 1. La idea: una promesa

Escriu el títol **abans** de gravar. Si no promet res concret, encara no tens vídeo.

| Fluix | Millor |
| --- | --- |
| «Les VLAN» | «Per què els convidats no poden veure el teu servidor» |
| «Configuració de Nginx» | «Aquest web s'acaba de trencar. L'arreglem en 5 minuts» |

I compleix la promesa. Un títol que enganya fa marxar la gent.

## 2. El guió

| Tros | Què hi passa |
| --- | --- |
| **0:00 a 0:10** | El problema o el resultat, ja a la pantalla. Sense «hola, benvinguts» |
| **0:10 a 0:30** | Què sabràs fer al final |
| **Cos** | Una idea, una prova, i la següent. Cada minut ha de canviar alguna cosa a la pantalla |
| **Final** | Què ha de **fallar** i què fer ara. Prou |

Els primers 30 segons compten: YouTube mesura [quanta gent hi continua](https://support.google.com/youtube/answer/9314415) i recomana [refer-los](https://support.google.com/youtube/answer/12942217) si no en queda prou.

## 3. Gravar

**Inverteix per aquest ordre.** El so va primer: una imatge normal es perdona; un so dolent, no.

1. **Micròfon** a prop de la boca, i una habitació sense eco. Cortines i roba ajuden.
2. **Llum** de cara, no al darrere. Una finestra ja serveix.
3. **Suport** perquè la càmera no es mogui. El mòbil, per la càmera del darrere, és un bon començament.
4. **Càmera**, l'últim. I només si vols sortir-hi: la cara és opcional.

A OBS, posa la veu i el so de l'ordinador en [pistes separades](https://obsproject.com/kb/multiple-audio-track-recording-guide): després podràs corregir l'una sense tocar l'altra.

## 4. Muntar

Amb qualsevol editor de la [pàgina 4](muntatge.md), i en aquest ordre:

- [ ] **Treu** silencis, repeticions i tot el que no explica res. És on més hi guanyes
- [ ] **Apropa** la part de la pantalla de què parles
- [ ] **Un text curt** per a cada idea clau. No un paràgraf
- [ ] **Iguala la veu** i, si hi ha música, que no la tapi
- [ ] **Una correcció de color** i prou, igual per a tot el vídeo
- [ ] **Subtítols** corregits a mà
- [ ] Mira'l **al mòbil**, un cop sense so i un cop sense imatge

### Animacions com les dels millors canals

| Eina lliure | Per a què |
| --- | --- |
| **[Manim](https://www.manim.community/)** 0.22 | Animacions precises fetes amb Python. N'és l'origen el canal 3Blue1Brown. Una IA en pot escriure l'esborrany; tu comproves que és correcte |
| **[Blender](https://www.blender.org/)** | 3D i logotips que es mouen. Molt potent i lent d'aprendre |
| **[Audacity](https://www.audacityteam.org/)** 4 | Netejar i igualar la veu |
| **[Inkscape](https://inkscape.org/)** 1.4 i **[GIMP](https://www.gimp.org/downloads/)** 3.2 | Esquemes, rètols i miniatures |

Una animació feta amb codi té el mateix avantatge que VHS: si canvia una dada, es torna a fer sola.

## 5. Miniatura i títol

- Tres o quatre paraules, grosses. Mira-la a la mida d'un segell.
- Una captura **real** del que passa al vídeo, amb una cosa ressaltada.
- YouTube deixa [provar fins a tres títols i miniatures](https://support.google.com/youtube/answer/16391400) i es queda amb la que fa mirar més estona.

## 6. Publicar

| Cosa | Com |
| --- | --- |
| **Format** | MP4, H.264 i so a 48 kHz: [recomanació de YouTube](https://support.google.com/youtube/answer/1722171). `munta.sh exporta` serveix de punt de partida |
| **Capítols** | A la descripció, amb [tres marques de temps com a mínim](https://support.google.com/youtube/answer/9884579), i la primera a 00:00 |
| **Música** | La [biblioteca de YouTube](https://support.google.com/youtube/answer/3376882). «Gratuïta» en un altre web [no és cap garantia](https://support.google.com/youtube/answer/15577610) |
| **IA** | YouTube obliga a [declarar el contingut fet o canviat amb IA que sembla real](https://support.google.com/youtube/answer/14328491). La regla del curs és més simple: es diu sempre |
| **Després** | Mira on marxa la gent i arregla-ho **al vídeo següent** |

## On t'ajuda la IA

| Pas | Sí | No |
| --- | --- | --- |
| Idea i guió | Deu títols, preguntes que faria l'alumnat | Dades sense comprovar |
| Gravar | Dividir el guió en plans | Clonar la veu d'algú |
| Muntar | Subtítols, silencis, ordres de FFmpeg | Inventar una pantalla o el resultat d'una pràctica |
| Portada | Propostes de text i composició | Una captura que no existeix |

!!! danger "🔒 Un canal públic no és l'aula"
    - **Cap alumne**: ni cara, ni veu, ni nom, ni treballs, ni tampoc de fons.
    - Decideix si el canal és **teu o del centre** abans de començar, i parla-ho amb la direcció.
    - Protegeix el compte amb verificació en dos passos i no el deixis mai a una IA.
    - Una clau que surt un quart de segon ja ha sortit. Com més gent et mira, més de pressa la troben: passa sempre `revisa.py`.

## Dos equips: sense gastar i sense mirar el preu

| Per a | Sense gastar res | Si els diners no fossin el problema |
| --- | --- | --- |
| **Veu** | Els auriculars o el mòbil que ja tens, ben a prop i en una habitació amb roba | [Shure SM7dB](https://www.shure.com/en-US/products/microphones/sm7db): 549 US$. Demana una interfície d'àudio. Més senzill, per USB: [MV7+](https://www.shure.com/en-US/products/microphones/mv7) |
| **Llum** | Una finestra de cara | Dos [Elgato Key Light](https://www.elgato.com/us/en/p/key-light): 180 US$ cadascun |
| **Càmera** | El mòbil, per la càmera del darrere i ben aguantat. O cap: només pantalla i veu | [Sony FX5](https://electronics.sony.com/imaging/cinema-line-cameras/all-cinema-line-cameras/p/ilmefx5b) (juliol de 2026): 4.900 US$, **sense objectiu** |
| **Llegir el guió** | [Virtual Prompter](https://www.elgato.com/us/en/s/virtual-prompter), gratuït, o el text en gros sota la càmera | [Elgato Prompter XL](https://www.elgato.com/us/en/p/prompter-xl): 600 US$ |
| **Gravar la pantalla** | OBS | OBS. Aquí no cal pagar |
| **Muntar** | Shotcut o Kdenlive | DaVinci Resolve Studio amb l'[Editor Keyboard](https://www.blackmagicdesign.com/products/davinciresolve/keyboard): 669 US$ |
| **Ordinador** | El que tens, amb 8 GB de RAM per a HD | [Mac Studio M5 Max](https://www.apple.com/shop/buy-mac/mac-studio): des de 2.499 US$. O un PC amb gràfica de 16 GB o més |
| **Animació i miniatures** | Manim, Blender, Inkscape i GIMP | Els mateixos. O **una persona** que en sàpiga |
| **Música** | La biblioteca de YouTube | La mateixa, o una llicència pagada i guardada |
| **Total** | **0** | **Uns 9.600 US$**, sense objectiu, trípode, interfície d'àudio ni impostos |

Preus oficials dels Estats Units, del 31/12/2026. No hem provat res de la columna de la dreta: són exemples, no una llista de la compra.

!!! tip "En què gastaria primer, si en tinguessis"
    1. **Micròfon.** És l'únic canvi que nota tothom.
    2. **Temps.** Una tarda lliure per vídeo val més que una càmera.
    3. **Algú que munti.** El que diferencia un canal gran és l'equip de persones, no l'aparell.
    4. La càmera, l'última. Un vídeo de xarxes gairebé tot és pantalla.

!!! warning "Més equip vol dir més cosa a protegir"
    Càmeres, llums i teclats amb Wi-Fi o Bluetooth porten programari: posa'ls al dia i, si pots, en una xarxa a part. I si puges l'original
    a un núvol per muntar-lo entre dos, tampoc hi pot sortir cap alumne.

## Un pla realista

| Quan | Què |
| --- | --- |
| **Vídeo 1 a 3** | Mòbil o OBS, un micròfon senzill i Shotcut. Objectiu: que se senti bé i que no hi sobri res |
| **Vídeo 4 a 10** | Kdenlive o DaVinci, miniatures pròpies i una primera animació |
| **A partir d'aquí** | Mira les dades i decideix si et cal pagar. Abans, no |

Un vídeo així demana **moltes més hores** que un de `narra.py`. Reserva-ho per als temes que repeteixes cada curs.

## Comprova què has après

??? question "Tens 300 € i vols que els vídeos semblin professionals. Què compres primer?"
    Un micròfon i, si en queda, llum. Ni càmera ni editor: Kdenlive i Shotcut són gratuïts.

??? question "El teu vídeo perd la meitat de la gent als 20 segons. On és el problema?"
    Al començament o a la promesa: triga massa a arribar al tema, o el títol prometia una altra cosa.
