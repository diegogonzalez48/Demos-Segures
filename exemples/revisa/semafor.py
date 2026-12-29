#!/usr/bin/env python3
"""Semàfor d'un vídeo abans de lliurar-lo.

    python3 semafor.py demo.mp4 [subtitols.srt] [--maxim 90]

Mira el que es pot mesurar: durada, mida, so, subtítols i fuites. No sap si la
demo és bona ni si demostra el que diu. Surt amb 1 si hi ha cap vermell.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import revisa  # noqa: E402

TEMPS = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)")


def segons(t):
    h, m, s, ms = map(int, TEMPS.search(t).groups())
    return h * 3600 + m * 60 + s + ms / 1000


def llegeix_srt(text):
    blocs = []
    for bloc in re.split(r"\n\s*\n", text.strip().replace("\r", "")):
        linies = bloc.split("\n")
        i = next((i for i, l in enumerate(linies) if "-->" in l), None)
        if i is not None:
            a, b = linies[i].split("-->")
            blocs.append((segons(a), segons(b), " ".join(linies[i + 1:]).strip()))
    return blocs


def volum(fitxer):
    s = subprocess.run(["ffmpeg", "-hide_banner", "-i", fitxer, "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+|-inf)", s)
    return float(m.group(1)) if m else float("-inf")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video")
    p.add_argument("srt", nargs="?")
    p.add_argument("--maxim", type=float, default=90, help="durada màxima en segons")
    a = p.parse_args()
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", a.video],
                                  capture_output=True, text=True, check=True).stdout)
    per_tipus = {}
    for s in d["streams"]:
        per_tipus.setdefault(s["codec_type"], s)
    r = []
    t = float(d["format"]["duration"])
    r.append(("verd" if t <= a.maxim else "vermell", f"Durada: {t:.0f} s (màxim {a.maxim:.0f})"))
    v = per_tipus["video"]
    r.append(("verd" if v["height"] >= 720 else "vermell", f"Mida: {v['width']}×{v['height']} (mínim 720 d'alt)"))
    if "audio" not in per_tipus:
        r.append(("groc", "Sense so: aleshores el text ha d'explicar-ho tot"))
    else:
        vol = volum(a.video)
        r.append(("verd" if -30 <= vol <= -10 else "groc", f"Volum mitjà: {vol:.0f} dB"))
    srt = pathlib.Path(a.srt).read_text(encoding="utf-8") if a.srt else ""
    if not srt and "subtitle" in per_tipus:
        srt = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-map", "0:s:0", "-f", "srt", "-"],
                             capture_output=True, text=True).stdout
    if not srt:
        r.append(("vermell", "Sense subtítols: hi ha qui no el podrà seguir"))
    else:
        rapids = [b for b in llegeix_srt(srt) if len(b[2]) / max(b[1] - b[0], .1) > 20]
        r.append(("groc" if rapids else "verd", f"Subtítols: {len(llegeix_srt(srt))} blocs, {len(rapids)} massa ràpids de llegir"))
    fuites = revisa.al_video(a.video) + [("srt", n, x) for n, x in (revisa.al_text(srt) if a.srt else [])]
    # La durada i el codificador no compten; el comentari que avisa de la IA, tampoc.
    fuites = [f for f in fuites if not (f[0] == "metadades" and f[2].startswith("Veu sintètica"))]
    r.append(("vermell" if fuites else "verd", f"Fuites: {len(fuites)}" + (" (mira-les amb revisa.py)" if fuites else "")))
    icona = {"verd": "🟢", "groc": "🟡", "vermell": "🔴"}
    for color, text in r:
        print(icona[color], text)
    sys.exit(any(c == "vermell" for c, _ in r))


if __name__ == "__main__":
    main()
