# L4 · Retallar i subtitular

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Quatre operacions i prou: retallar, tapar, unir i exportar. I subtítols, sempre. Les transicions no demostren res.

## Les quatre operacions

```bash
m=exemples/munta/munta.sh
$m retalla  original.mkv 3 78 a.mp4                    # del segon 3 al 78
$m tapa     a.mp4 200 340 600 60 12 15 b.mp4           # x y ample alt, del segon 12 al 15
$m uneix    tot.mp4 titol.mp4 b.mp4                    # de la mateixa mida
$m exporta  tot.mp4 entrega.mp4 subtitols.srt          # so igualat i sense metadades
```

L'original no es toca mai. Vols fer-ho amb ratolí? **Shotcut** (`sudo apt install shotcut`) fa el mateix. Per als subtítols, fes servir Whisper com aquí sota: la versió d'Ubuntu té una [fallada corregida més tard](https://www.shotcut.org/download/releasenotes/) en baixar els models. La posició d'un rectangle es veu obrint una captura del vídeo amb qualsevol editor d'imatges.

??? example "Què hi ha a dins de munta.sh"
    ```bash
    --8<-- "exemples/munta/munta.sh"
    ```

!!! danger "🔒 Rectangle sòlid, no borrós"
    I comprova-ho: `revisa.py b.mp4`. Si la clau surt mig segon abans del rectangle, ha sortit.

<figure markdown="span">
  ![Un text pixelat encara es pot reconstruir; un rectangle sòlid no conserva res](assets/borros-o-solid.svg){ width="800" }
</figure>

## Subtítols

Serveixen a qui no hi sent, a qui no té el català com a llengua i a qui ho mira a l'autobús. Un `.srt` és text:

```text
1
00:00:00,500 --> 00:00:04,000
Vull demostrar que l'administració ja no és pública.
```

Els pots escriure a mà, o demanar un esborrany a **Whisper**, que funciona al teu equip sense enviar res:

```bash
sudo apt install whisper.cpp
curl -LO https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin
echo "465707469ff3a37a2b9b8d8f89f2f99de7299dac  ggml-base.bin" | sha1sum -c
ffmpeg -i entrega.mp4 -ar 16000 -ac 1 veu.wav
whisper-cli -m ggml-base.bin -l ca -osrt -of subtitols veu.wav
```

!!! note "El paquet d'Ubuntu va endarrerit"
    Ubuntu 26.04 porta la 1.8. Una [fallada en obrir models manipulats](https://ubuntu.com/security/CVE-2026-110810) s'arregla a la
    1.9.5, i Ubuntu encara no l'havia avaluada el 31/12/2026. Fes servir **només** el model de dalt i comprova'n l'empremta.

!!! warning "Corregeix-los"
    Whisper escriu malament justament el que importa: noms d'ordres, d'equips i sigles. I de vegades s'inventa frases en els silencis. 

    Un cas real, amb aquest mateix model i el vídeo de la secció docent:

    | Es diu | Whisper escriu |
    | --- | --- |
    | «Amb les **VLAN**, un commutador es comporta…» | «Amb les **blancs**, un comutador es comporta…» |
    | «…els servidors i la **Wi-Fi** dels convidats» | «…els servidors i **l'abif i** dels convidats» |

## El semàfor

Abans de lliurar:

```bash
python3 exemples/revisa/semafor.py entrega.mp4 subtitols.srt
```

```text
🟢 Durada: 78 s (màxim 90)
🟢 Mida: 1920×1080 (mínim 720 d'alt)
🟢 Volum mitjà: -18 dB
🟡 Subtítols: 14 blocs, 2 massa ràpids de llegir
🔴 Fuites: 1 (mira-les amb revisa.py)
```

Mesura el que es pot mesurar. **No sap si la demo és bona.**

## Comprova què has après

??? question "Per què «exporta» esborra les metadades?"
    Perquè hi pot haver el teu nom, el programa i la ruta de la teva carpeta. No fan cap falta per veure el vídeo.

??? question "Has tapat una clau de debò amb un rectangle. Ja està?"
    No. La clau ha estat en un fitxer que has mogut i potser compartit. Canvia-la.
