#!/usr/bin/env python3
"""De les diapositives al vídeo narrat, en aquest equip i sense cap servei al núvol.

    python3 narra.py tema.md --veu espeak -o tema.mp4
    python3 narra.py tema.md --veu piper --model ca_ES-upc_ona-medium --dades ~/veus -o tema.mp4
    python3 narra.py tema.md --veu meva --gravacions veu/ -o tema.mp4

tema.md és una presentació de Marp; el que es diu és a les notes (<!-- ... -->)
de cada diapositiva. Amb «meva», la carpeta té una gravació per diapositiva:
01.wav, 02.wav… Crea també els subtítols (.srt).

Si la veu és sintètica, el vídeo ho diu tota l'estona en un rètol i a les metadades.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import tempfile

PAUSA = 0.7     # segons de silenci després de cada diapositiva
AVIS = "Veu sintètica generada amb IA"


def executa(*ordre, entrada=None):
    r = subprocess.run([str(x) for x in ordre], capture_output=True, text=True,
                       **({"input": entrada} if entrada else {"stdin": subprocess.DEVNULL}))
    if r.returncode:
        sys.exit(f"Ha fallat {ordre[0]}:\n{(r.stderr or r.stdout)[-1500:]}")
    return r.stdout


def durada(fitxer):
    return float(executa("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fitxer))


def notes(md):
    """El text de cada diapositiva. Marp el treu; una línia amb --- separa les diapositives."""
    return [" ".join(t.split()) for t in re.split(r"\n+---\n+", executa("marp", "--no-stdin", md, "--notes", "-o", "-").strip("\n"))]


def hora(s):
    ms = round(s * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def trossos(text, maxim=84):
    """Frases curtes per als subtítols: talla als punts i, si cal, a les comes i als espais."""
    surt = []
    for frase in re.split(r"(?<=[.!?…])\s+", text):
        actual = ""
        for part in re.split(r"(?<=[,;:])\s+|\s+(?=\S+$)", frase) if len(frase) > maxim else [frase]:
            for mot in ([part] if len(part) <= maxim else part.split()):
                if actual and len(actual) + 1 + len(mot) > maxim:
                    surt.append(actual)
                    actual = ""
                actual = f"{actual} {mot}".strip()
        if actual:
            surt.append(actual)
    return surt


def parla(a, text, i, desti):
    if a.veu == "espeak":
        executa("espeak-ng", "-v", a.idioma, "-s", "150", "-w", desti, "--stdin", entrada=text)
    elif a.veu == "piper":
        executa(sys.executable, "-m", "piper", "-m", a.model, "--data-dir", a.dades, "-f", desti, entrada=text)
    else:
        orig = pathlib.Path(a.gravacions) / f"{i:02}.wav"
        if not orig.exists():
            sys.exit(f"Falta la teva gravació {orig}. Has de llegir: «{text}»")
        executa("ffmpeg", "-v", "error", "-y", "-i", orig, desti)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("diapositives")
    p.add_argument("--veu", choices=("espeak", "piper", "meva"), required=True)
    p.add_argument("--idioma", default="ca", help="idioma d'espeak-ng")
    p.add_argument("--model", default="ca_ES-upc_ona-medium", help="veu de Piper")
    p.add_argument("--dades", default=".", help="carpeta amb les veus de Piper")
    p.add_argument("--gravacions", default="veu", help="carpeta amb 01.wav, 02.wav…")
    p.add_argument("-o", "--sortida", default="video.mp4")
    a = p.parse_args()
    sortida = pathlib.Path(a.sortida)
    textos = notes(a.diapositives)
    sintetica = a.veu != "meva"
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        executa("marp", "--no-stdin", a.diapositives, "--images", "png", "--image-scale", "1.5", "-o", d / "p.png")
        imatges = sorted(d.glob("p.*.png"))
        buides = [i for i, t in enumerate(textos, 1) if not t]
        if len(imatges) != len(textos) or buides:
            sys.exit(f"{len(imatges)} diapositives i {len(textos)} notes. Sense text: {buides or 'cap'}")
        ordre, filtres, subs, t = [], [], [], 0.0
        for i, (imatge, text) in enumerate(zip(imatges, textos), 1):
            so = d / f"{i:02}.wav"
            parla(a, text, i, so)
            llarg = durada(so)
            ordre += ["-loop", "1", "-framerate", "25", "-t", f"{llarg + PAUSA:.3f}", "-i", imatge, "-i", so]
            n = 2 * (i - 1)
            filtres.append(f"[{n}:v]scale=1920:1080:force_original_aspect_ratio=decrease,"
                           f"pad=1920:1080:-1:-1:white,setsar=1,format=yuv420p[v{i}];"
                           f"[{n + 1}:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur={PAUSA},"
                           f"atrim=0:{llarg + PAUSA:.3f}[a{i}]")
            parts = trossos(text)
            lletres, ara = sum(map(len, parts)), t
            for tros in parts:
                fi = ara + llarg * len(tros) / lletres
                subs.append((ara, fi, tros))
                ara = fi
            t += llarg + PAUSA
        rotul = ""
        if sintetica:
            (d / "avis.txt").write_text(AVIS, encoding="utf-8")
            rotul = (f",drawtext=textfile={d / 'avis.txt'}:font='DejaVu Sans':fontsize=26:fontcolor=white:box=1:"
                     f"boxcolor=black@0.75:boxborderw=12:x=w-tw-36:y=36")
        parells = "".join(f"[v{i}][a{i}]" for i in range(1, len(textos) + 1))
        graf = ";".join(filtres) + f";{parells}concat=n={len(textos)}:v=1:a=1[vc][ac];[vc]null{rotul}[v];[ac]loudnorm=I=-16:TP=-1.5[a]"
        executa("ffmpeg", "-v", "error", "-y", *ordre, "-filter_complex", graf, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "22", "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                "-metadata", f"comment={AVIS if sintetica else ''}", "-movflags", "+faststart", sortida)
    srt = "\n".join(f"{i}\n{hora(x)} --> {hora(y)}\n{s}\n" for i, (x, y, s) in enumerate(subs, 1))
    sortida.with_suffix(".srt").write_text(srt, encoding="utf-8")
    print(f"{sortida}: {t:.0f} s, {len(textos)} diapositives, {len(subs)} subtítols")


if __name__ == "__main__":
    main()
