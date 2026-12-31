# C · Full de referència

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

| Vull… | Ordre |
| --- | --- |
| Gravar un guió | `vhs demo.tape` |
| Fer un guió a partir del que teclejo | `vhs record > demo.tape` |
| Gravar una sessió com a text | `asciinema rec -i 2 sessio.cast` |
| Buscar fuites | `python3 exemples/revisa/revisa.py FITXERS` |
| Comprovar abans de lliurar | `python3 exemples/revisa/semafor.py demo.mp4 subtitols.srt` |
| Retallar del segon 3 al 78 | `munta.sh retalla a.mp4 3 78 b.mp4` |
| Exportar net i amb subtítols | `munta.sh exporta a.mp4 b.mp4 subtitols.srt` |
| Veure metadades | `ffprobe demo.mp4` |
| Subtítols automàtics | `whisper-cli -m ggml-base.bin -l ca -osrt -of subtitols veu.wav` |
| Diapositives a PDF | `marp p.md --pdf --allow-local-files` |
| Apunts a vídeo narrat | `python3 exemples/docent/narra.py tema.md --veu piper -o tema.mp4` |

## Quan no va

| Passa això | Prova això |
| --- | --- |
| VHS diu `recording failed` | Mira la línia que assenyala. Sovint és un `Wait` que no ha trobat el text: l'ordre no ha donat el que esperaves |
| VHS: «parser error» amb la sortida | Posa un nom de fitxer relatiu (`Output demo.mp4`), no una ruta que comenci per `/` |
| Marp es queda esperant i no fa res | Dins d'un guió, afegeix `--no-stdin` |
| Marp no troba el navegador | `export CHROME_PATH=/ruta/al/chrome` |
| L'OCR no llegeix la pantalla | Lletra més grossa. Si l'OCR no la llegeix, la gent tampoc |
| `piper` obre un programa de ratolins | A Ubuntu, el paquet `piper` és una altra cosa. La veu és `piper-tts`, amb `pip` |
