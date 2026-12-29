#!/usr/bin/env python3
"""Busca el que no hauria de sortir en una demo: en un text o dins d'un vídeo.

    python3 revisa.py guio.md demo.tape sessio.cast subtitols.srt
    python3 revisa.py demo.mp4            (cal ffmpeg i tesseract)

En un vídeo mira quatre imatges per segon amb OCR, les metadades i els
subtítols incrustats. Surt amb 1 si troba res. No ho troba tot: el que no
llegeix l'OCR (lletra petita, una cara, el que dius) l'has de mirar tu.
"""
import concurrent.futures
import ipaddress
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

VIDEO = {".mp4", ".webm", ".mkv", ".mov", ".gif"}
DNS_CONEGUTS = {"1.1.1.1", "1.0.0.1", "8.8.8.8", "8.8.4.4", "9.9.9.9"}
PATRONS = [
    ("contrasenya a l'ordre", r"(?:\bmysql\b|\bmariadb\b|\bmysqldump\b).*?\s-p\S{3,}|\bsshpass\s+-p\s*\S+|--password[= ]\S+"),
    ("contrasenya o clau", r"\b\w*(?:PASS(?:WORD|WD)?|CONTRASENYA|SECRET|TOKEN|API[_ ]?KEY|CLAU)\w*\s*[=:]\s*['\"]?[^\s'\"$]{4,}"),
    ("contrasenya dita", r"contrasenya (?:és|es)\s+\S+"),
    ("capçalera d'autorització", r"\bBearer\s+[\w.\-]{12,}"),
    ("clau privada", r"BEGIN [A-Z ]*PRIVATE KEY"),
    ("correu", r"\b[\w.+-]+@(?:[\w-]+\.)+(?!lab\b|local\b|test\b)[a-z]{2,}\b(?!\.\w)"),
    ("telèfon", r"(?<![\d.])[67]\d{2}[ .]?\d{3}[ .]?\d{3}(?!\d)"),
    ("DNI", r"\b\d{8}-?[A-HJ-NP-TV-Z]\b"),
]
PATRONS = [(n, re.compile(p, re.I if n != "DNI" else 0)) for n, p in PATRONS]
IPV4 = re.compile(r"(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])")


def al_text(text):
    """Retorna [(tipus, tros)] sense repetits."""
    trobat = []
    for linia in text.splitlines():
        for nom, patro in PATRONS:
            trobat += [(nom, m.group(0).strip()) for m in patro.finditer(linia)]
        for ip in IPV4.findall(linia):
            try:
                a = ipaddress.ip_address(ip)
            except ValueError:
                continue
            xarxa_lab = any(a in ipaddress.ip_network(n) for n in
                            ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "127.0.0.0/8", "169.254.0.0/16", "0.0.0.0/8", "224.0.0.0/3"))
            if not xarxa_lab and ip not in DNS_CONEGUTS:
                trobat.append(("IP pública", ip))
    return list(dict.fromkeys(trobat))


def tapa(s):
    """Per no tornar a ensenyar el secret a la pantalla on el busques."""
    return s if len(s) < 8 else s[: max(4, len(s) // 2)] + "…"


def _llegeix(imatge):
    r = subprocess.run(["tesseract", str(imatge), "-", "--psm", "6"], capture_output=True, text=True,
                       env={**os.environ, "OMP_THREAD_LIMIT": "1"})
    return r.stdout


def _fosc(fitxer):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", fitxer, "-vf", "scale=1:1,format=gray", "-frames:v", "1",
                        "-f", "rawvideo", "-"], capture_output=True, check=True)
    return r.stdout[0] < 110


def al_video(fitxer, per_segon=4):
    """Retorna [(on, tipus, tros)]."""
    fitxer, trobat = str(fitxer), []
    dades = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", fitxer],
                                      capture_output=True, text=True, check=True).stdout)
    for clau, valor in (dades["format"].get("tags") or {}).items():
        if clau.lower() in ("artist", "author", "comment", "location", "title", "copyright", "description") or al_text(valor):
            trobat.append(("metadades", clau, valor))
    if any(s["codec_type"] == "subtitle" for s in dades["streams"]):
        srt = subprocess.run(["ffmpeg", "-v", "error", "-i", fitxer, "-map", "0:s:0", "-f", "srt", "-"],
                             capture_output=True, text=True).stdout
        trobat += [("subtítols", n, t) for n, t in al_text(srt)]
    with tempfile.TemporaryDirectory() as d:
        nega = ",negate" if _fosc(fitxer) else ""
        subprocess.run(["ffmpeg", "-v", "error", "-i", fitxer, "-map", "0:v:0", "-vf",
                        f"fps={per_segon},mpdecimate=hi=200:lo=64:frac=0.0005,scale=1920:-2,format=gray{nega}",
                        "-fps_mode", "passthrough", "-frame_pts", "1", f"{d}/%06d.png"], check=True)
        imatges = sorted(pathlib.Path(d).glob("*.png"))
        with concurrent.futures.ThreadPoolExecutor(os.cpu_count()) as p:
            textos = list(p.map(_llegeix, imatges))
    vist = set()
    for imatge, text in zip(imatges, textos):
        for nom, tros in al_text(text):
            # Mentre s'escriu, la mateixa clau surt lletra a lletra: n'hi ha prou amb el començament.
            marca = (nom, re.sub(r"\W", "", tros)[:9].lower())
            if marca not in vist:
                vist.add(marca)
                s = int(imatge.stem) / per_segon
                trobat.append((f"{int(s // 60)}:{s % 60:05.2f}", nom, tros))
    return trobat


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total = 0
    for f in map(pathlib.Path, sys.argv[1:]):
        if f.suffix.lower() in VIDEO:
            coses = al_video(f)
        else:
            text = f.read_text(encoding="utf-8", errors="replace")
            if f.suffix == ".cast":     # asciicast: el text surt a trossos dins de JSON
                text = "".join(e[2] for e in map(json.loads, text.splitlines()[1:]) if e[1] == "o")
                text = re.sub(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|\][^\x07]*\x07)", "", text)
            coses = [("text", n, t) for n, t in al_text(text)]
        total += len(coses)
        print(f"{f}: {'res sospitós' if not coses else str(len(coses)) + ' coses per mirar'}")
        for on, nom, tros in coses:
            print(f"   {on:>10}  {nom:<26} {tapa(tros)}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
