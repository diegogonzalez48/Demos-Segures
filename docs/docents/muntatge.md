# 4 · Si vols anar més enllà

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Amb `narra.py` ja pots fer classe. Aquesta pàgina és per si tens un bon ordinador, t'agrada muntar, estàs disposat a pagar o vols
    aprendre'n l'equivalent lliure. **Cap d'aquests editors s'ha provat aquí.**

<figure markdown="span">
  ![Cinc casos i per quin editor començar en cada un](../assets/quin-editor.svg){ width="800" }
</figure>

## Lliures

No costen res, no demanen compte i funcionen a Linux, Windows i Mac.

| Editor | Què hi guanyes | Ordinador | Compte amb |
| --- | --- | --- | --- |
| **[Shotcut](https://www.shotcut.org/)** 26.11 | Retallar, unir, textos i [subtítols automàtics](https://forum.shotcut.org/pub/speech-to-text-subtitles) amb Whisper, al teu equip | Normal | Si fas servir els subtítols automàtics, **no** agafis el d'Ubuntu 26.04 (26.1): la [26.9.27](https://www.shotcut.org/download/releasenotes/) corregeix una fallada en baixar els models |
| **[Kdenlive](https://kdenlive.org/download/)** 26.12 | Moltes pistes, [subtítols i tria de clips a partir del que es diu](https://docs.kdenlive.org/en/effects_and_filters/speech_to_text.html), i [treure el fons](https://kdenlive.org/news/2026/state-2026/) | [8 GB de RAM per a HD, 16 per a 4K](https://docs.kdenlive.org/en/getting_started/installation.html) | Els extres d'IA es configuren a part, i volen Python |

## Gratuït, però no lliure

**[DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve)** té una versió gratuïta molt completa: color, so, efectes i fins a 4K a 60 imatges per segon.

- **Va millor a Windows o Mac.** A Linux, el fabricant demana [32 GB de RAM i una gràfica amb 4 GB com a mínim](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=242039), i [la gratuïta no treballa amb H.264](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=232517), el format més habitual.
- **Les eines d'IA avançades** són a la versió de pagament i demanen una gràfica de 16 GB.

## De pagament

| Editor | Cost | Què hi guanyes | Compte amb |
| --- | --- | --- | --- |
| **[DaVinci Resolve Studio](https://www.blackmagicdesign.com/products/davinciresolve/studio)** | 295 US$, **una sola vegada** | Editar pel text, treure el soroll i control des d'una IA | Bon ordinador i hores per aprendre'l |
| **[Adobe Premiere](https://www.adobe.com/products/premiere/plans.html)** | 22,99 US$ al mes, amb compromís d'un any. Hi ha [pla per a docents](https://www.adobe.com/products/premiere/features.html): 19,99 el primer any i 39,99 després, amb totes les aplicacions | El més conegut. Editar pel text i eines d'IA | Si deixes de pagar, deixes de poder editar els projectes. [Només Windows i Mac](https://helpx.adobe.com/premiere/desktop/get-started/technical-requirements/adobe-premiere-pro-technical-requirements.html) |
| **[Final Cut Pro](https://www.apple.com/final-cut-pro/)** | 299,99 US$ una vegada, o dins d'una subscripció de 12,99 al mes | Ràpid si ja tens un Mac | Només Mac i iPad |

Preus dels Estats Units, sense impostos. **Pregunta abans al centre**: potser ja té llicència. No paguis tu una eina que la feina necessita.

## Si ja en saps un, quin és l'equivalent lliure?

| Fas això | Lliure |
| --- | --- |
| Retallar i unir | Shotcut o Kdenlive |
| Editar a partir del text | Kdenlive, amb el reconeixement de veu |
| Subtítols automàtics | Shotcut, Kdenlive o `whisper-cli` ([L4](../l4-muntatge.md)) |
| Baixar la música quan parles | Shotcut i Kdenlive en porten una opció |
| Repetir el mateix muntatge cada curs | `munta.sh` i VHS: aquí les ordres hi guanyen |
| Color de cinema i efectes complexos | No n'hi ha cap d'igual. DaVinci gratuït és el que s'hi acosta més |

## Que una IA controli l'editor

| Programa | Avui |
| --- | --- |
| **FFmpeg, VHS, Marp** | Són ordres: un agent ja les sap executar, sense MCP |
| **DaVinci Resolve Studio** | [MCP del fabricant](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=239823) des de la 21.1. A la versió gratuïta, no |
| **Premiere** | Adobe n'ha ensenyat una [mostra prèvia](https://news.adobe.com/news/2026/11/adobe-transforms-creative-cloud-tools), el novembre de 2026 |
| **Shotcut** | [Diuen que en tenen previst un](https://forum.shotcut.org/t/ai-assisted-video-editing/51556). Exportar ja es pot fer amb una ordre |

Els límits són els de [l'assistent](agent.md): carpeta a part, còpia del projecte, permís per a cada acció i el vistiplau de la direcció.

!!! danger "🔒 El que no canvia, paguis o no"
    - **Cap dada, veu ni cara d'alumnes**, i menys en un editor que ho puja al núvol.
    - A Premiere, els crèdits d'IA serveixen també per a [models d'altres empreses](https://www.adobe.com/products/premiere.html). Mira [què fan amb el que hi puges](https://diegogonzalez48.github.io/IA-Segura/multimedia/#que-fan-amb-el-que-hi-puges).
    - No allarguis ni canviïs amb IA un clip d'una pràctica: ensenyaria una cosa que no ha passat.
    - Passa el vídeo acabat per `revisa.py` i `semafor.py`, l'hagis fet amb el que l'hagis fet.

## Per aprendre'n, sense pagar

- [Guia de Shotcut](https://www.shotcut.org/stockmedia/Shotcut%20User%20Guide.pdf), en PDF i en anglès.
- [Manual de Kdenlive](https://docs.kdenlive.org/en/).
- [Llibres oficials de DaVinci](https://www.blackmagicdesign.com/products/davinciresolve/training): gratuïts, i es poden seguir amb la versió gratuïta.

**Per provar-ho sense risc:** agafa un vídeo teu de dos minuts i fes-hi només tres coses: retallar, posar un títol i afegir subtítols. Si en una tarda no ho has
aconseguit, o no t'ha agradat, torna a `narra.py`. No has perdut res.

L'editor és només una part. El procés sencer: [Com un youtuber professional](youtuber.md).

## Comprova què has après

??? question "Tens Linux i 16 GB de RAM. Un company et recomana DaVinci gratuït. Què fas?"
    Començar per Kdenlive o Shotcut. A Linux, DaVinci demana 32 GB i la versió gratuïta no treballa amb H.264.

??? question "Pagar Premiere farà que els teus vídeos expliquin millor una VLAN?"
    No. Faran més goig. El que explica és el guió, i això ja ho tens de la [pàgina 1](apunts.md).
