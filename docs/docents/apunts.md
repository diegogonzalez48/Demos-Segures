# 1 · Dels apunts al vídeo

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Escrius les diapositives en Markdown i, a sota de cada una, el que s'ha de dir. Una ordre en fa el vídeo, la veu i els subtítols. **Res no surt del teu equip.**

## Preparar-ho

```bash
sudo apt install ffmpeg espeak-ng python3-venv      # i Marp, de la L6
python3 -m venv ~/veus && ~/veus/bin/pip install piper-tts==1.9.3
~/veus/bin/python -m piper.download_voices --download-dir ~/veus ca_ES-upc_ona-medium
echo "d210b23fe4752d116136c34c47fe4777ddb78d79dd5076a50a483034d5df0e1d  $HOME/veus/ca_ES-upc_ona-medium.onnx" | sha256sum -c
```

**Piper** és la veu. Funciona sense targeta gràfica. La veu `upc_ona` surt d'enregistraments de la UPC amb llicència **CC BY-SA 3.0**: si publiques el vídeo, cita-la. N'hi ha prou amb «Veu sintètica: Piper, upc_ona (UPC, Festcat)» a la descripció.

!!! warning "`sudo apt install piper` no és això"
    A Ubuntu, el paquet `piper` configura ratolins per a jocs. El que busques és `piper-tts`, amb `pip`.

## 1. L'esborrany del guió

Aquí és on la IA estalvia més temps. Obre l'assistent que tingui autoritzat el centre i enganxa-hi **els teus apunts**, sense noms ni dades de ningú:

```text
Fes una presentació de Marp de cinc diapositives, en català, per a alumnat de primer d'ASIX.
Tema: què és una VLAN. Fes servir NOMÉS els apunts de sota.
- Una idea per diapositiva. El títol diu la idea.
- A les notes (<!-- -->), el que diré: frases de menys de vint paraules, to proper, sense «benvinguts».
- Comença amb un problema, no amb una definició.
- Si et falta una dada, escriu [COMPROVAR]. No te la inventis.

APUNTS:
...
```

## 2. Corregir-lo

És la part que fa que el vídeo sigui teu.

- [ ] Llegeix-lo **en veu alta**. On t'entrebanquis, reescriu
- [ ] Busca `[COMPROVAR]`, i comprova també el que no ha marcat
- [ ] Executa cada ordre que hi surti
- [ ] Treu adjectius: «potent», «fonamental», «essencial»
- [ ] Posa-hi un exemple del teu centre que la IA no podia saber

## 3. Fer el vídeo

```bash
cd exemples/docent
~/veus/bin/python narra.py tema.md --veu piper --dades ~/veus -o tema.mp4
```

L'exemple, de mig minut, triga uns deu segons a fer-se. Deixa també `tema.srt` al costat. Els subtítols són **exactes**, perquè surten del text que has escrit: no els ha endevinat cap transcriptor.

??? example "El fitxer d'exemple, tema.md"
    ```markdown
    --8<-- "exemples/docent/tema.md"
    ```

### Amb la teva veu

És la millor opció, i no demana gaire més. Grava un `.wav` per diapositiva (`01.wav`, `02.wav`…) llegint les notes:

```bash
python3 narra.py tema.md --veu meva --gravacions veu/ -o tema.mp4
```

Si et falta una gravació, et diu quina i què hi has de llegir. No hi surt cap rètol de veu sintètica, perquè no n'hi ha.

## 4. Revisar i publicar

```bash
python3 ../revisa/semafor.py tema.mp4 tema.srt --maxim 240
```

I mira-te'l sencer. **Escolta com pronuncia les sigles**: si diu malament `nginx` o `VLAN`, escriu-ho a les notes tal com sona i corregeix després el `.srt`.

!!! tip "Quan canviï la versió"
    Corregeix una línia de `tema.md`, torna a executar l'ordre i tens el vídeo nou. Guarda el `.md` a Git: és l'original. El vídeo només n'és una còpia.

## Una demo que es grava sola

Per a un panell web, **Playwright** segueix un guió, marca els clics i hi posa títols de capítol:

```python
--8<-- "exemples/docent/panell.py"
```

```bash
~/veus/bin/pip install playwright && ~/veus/bin/playwright install chromium ffmpeg
python3 ../servei/web.py tancat &
~/veus/bin/python panell.py panell.webm
```

L'exemple només accepta webs del teu equip, a propòsit. Per a un Zabbix o un OPNsense de laboratori, canvia aquesta comprovació sabent què fas: **la sessió iniciada també queda gravada**.
