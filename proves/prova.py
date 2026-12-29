#!/usr/bin/env python3
"""Proves dels exemples de Demos segures.

    python3 proves/prova.py            el curs (ffmpeg, tesseract, vhs, asciinema, marp, espeak-ng)
    python3 proves/prova.py ia         els annexos docents (Piper, Whisper i Playwright)
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

A = pathlib.Path(__file__).resolve().parents[1]
E = A / "exemples"
sys.path.insert(0, str(E / "revisa"))
import revisa  # noqa: E402

D = pathlib.Path(tempfile.mkdtemp())
resultats = []


def ex(*o, cwd=None, codi=0, env=None):
    r = subprocess.run([str(x) for x in o], cwd=cwd, capture_output=True, text=True, stdin=subprocess.DEVNULL,
                       env={**os.environ, **(env or {})})
    if codi is not None and r.returncode != codi:
        raise AssertionError(f"{o[0]} ha sortit amb {r.returncode}: {(r.stdout + r.stderr)[-900:]}")
    return r.stdout + r.stderr


def prova(nom):
    def deco(f):
        try:
            nota = f() or ""
            resultats.append(True)
            print(f"✔ {nom} {nota}", flush=True)
        except Exception as e:      # noqa: BLE001
            resultats.append(False)
            print(f"✖ {nom}: {type(e).__name__}: {e}", flush=True)
        return f
    return deco


def curs():
    @prova("L1 · revisa.py troba el que ha de trobar en un text")
    def _():
        dolents = ["mysql -u root -pSecreta99 x", "API_KEY=abcd1234", "password: hola123", "-----BEGIN OPENSSH PRIVATE KEY-----",
                   "nom@example.com", "truca al 612 345 678.", "12345678Z", "203.0.113.45", "Authorization: Bearer abcdefghijkl123",
                   "sshpass -p Tardor2026 ssh x", "la contrasenya és Primavera"]
        for t in dolents:
            assert revisa.al_text(t), t

    @prova("L1 · i no s'espanta amb el que és normal")
    def _():
        for t in ["ssh admin@srv01.empresa.lab", "ping 192.168.10.1", "nslookup empresa.lab 1.1.1.1", "nginx 1.30.2",
                  "export CLAU=$CLAU_ADMIN", "mysql -u root -p botiga", "La clau pública es pot ensenyar", "mysql -h srv -p"]:
            assert not revisa.al_text(t), (t, revisa.al_text(t))

    @prova("L2 · la demo amb VHS es grava i no porta fuites")
    def _():
        s = D / "servei"
        shutil.copytree(E / "servei", s)
        ex("vhs", "demo.tape", cwd=s)
        assert not revisa.al_video(s / "demo.mp4") and not revisa.al_text((s / "demo.tape").read_text())
        text = "".join(revisa._llegeix(f) for f in fotos(s / "demo.mp4", 1))
        assert all(m in text for m in ("administracio", "Prohibit", "empresa")), text
        return f"({float(sonda(s / 'demo.mp4')):.0f} s)"

    @prova("L2 · asciinema grava text i revisa.py hi busca")
    def _():
        c = D / "s.cast"
        ex("asciinema", "rec", "-q", "-c", "echo API_KEY=demo_1234; echo net", c, env={"TERM": "xterm"})
        assert "contrasenya o clau" in ex(sys.executable, E / "revisa/revisa.py", c, codi=1)

    @prova("Lab 1 · les onze fuites de la gravació")
    def _():
        t = revisa.al_video(E / "lab1/dolenta.mp4")
        assert len(t) == 11, t
        assert sum(x[0] == "metadades" for x in t) == 3 and sum(x[0] == "subtítols" for x in t) == 2

    @prova("Lab 1 · la gravació es pot tornar a fer")
    def _():
        s = D / "lab1"
        shutil.copytree(E / "lab1", s)
        ex("./genera.sh", cwd=s)
        assert len(revisa.al_video(s / "dolenta.mp4")) == 11

    m = E / "munta/munta.sh"

    @prova("L4 · tapar amb un rectangle amaga la clau")
    def _():
        v = E / "lab1/dolenta.mp4"
        assert any("mysql" in x[2] for x in revisa.al_video(v))
        ex(m, "tapa", v, 0, 0, 1280, 720, 0, 60, D / "tapat.mp4")
        assert not [x for x in revisa.al_video(D / "tapat.mp4") if ":" in x[0]]

    @prova("L4 · retallar, unir i exportar")
    def _():
        v = D / "servei/demo.mp4"
        ex(m, "retalla", v, 1, 5, D / "a.mp4")
        ex(m, "retalla", v, 6, 9, D / "b.mp4")
        ex(m, "uneix", D / "u.mp4", D / "a.mp4", D / "b.mp4")
        assert 6.5 < float(sonda(D / "u.mp4")) < 7.5
        ex(m, "exporta", E / "lab1/dolenta.mp4", D / "net.mp4")
        assert not [x for x in revisa.al_video(D / "net.mp4") if x[0] in ("metadades", "subtítols")]

    @prova("L4 · el semàfor atura la dolenta i deixa passar la bona")
    def _():
        s = ex(sys.executable, E / "revisa/semafor.py", E / "lab1/dolenta.mp4", codi=1)
        assert "🔴 Fuites: 11" in s, s
        (D / "b.srt").write_text("1\n00:00:00,500 --> 00:00:04,000\nAra ningu no hi pot entrar.\n")
        ex(m, "exporta", D / "servei/demo.mp4", D / "bona.mp4", D / "b.srt")
        ex(sys.executable, E / "revisa/semafor.py", D / "bona.mp4")

    @prova("L6 · la plantilla de defensa surt en HTML, PDF i PPTX")
    def _():
        s = D / "defensa"
        shutil.copytree(E / "defensa", s)
        for f in ("html", "pdf", "pptx"):
            ex("marp", "--no-stdin", "defensa.md", "--allow-local-files", "-o", f"d.{f}", cwd=s)
            assert (s / f"d.{f}").stat().st_size > 10000
        assert (s / "d.pptx").read_bytes()[:2] == b"PK"

    @prova("Docents · vídeo narrat amb veu sintètica, rètol i subtítols")
    def _():
        ex(sys.executable, E / "docent/narra.py", E / "docent/tema.md", "--veu", "espeak", "-o", D / "t.mp4")
        ex(sys.executable, E / "revisa/semafor.py", D / "t.mp4", D / "t.srt")
        assert "sint" in retol(D / "t.mp4")
        assert "Veu sintètica" in ex("ffprobe", "-v", "error", "-show_entries", "format_tags=comment", D / "t.mp4")

    @prova("Docents · amb la teva veu no surt el rètol")
    def _():
        veu = D / "veu"
        veu.mkdir()
        for i in (1, 2, 3):
            ex("espeak-ng", "-v", "ca", "-w", veu / f"{i:02}.wav", "prova de veu")
        ex(sys.executable, E / "docent/narra.py", E / "docent/tema.md", "--veu", "meva", "--gravacions", veu, "-o", D / "m.mp4")
        assert "sint" not in retol(D / "m.mp4")
        (veu / "02.wav").unlink()
        assert "Falta la teva gravació" in ex(sys.executable, E / "docent/narra.py", E / "docent/tema.md", "--veu", "meva",
                                              "--gravacions", veu, "-o", D / "x.mp4", codi=1)


def ia():
    dades = os.environ.get("VEUS", str(D))

    @prova("Docents · veu catalana amb Piper")
    def _():
        ex(sys.executable, E / "docent/narra.py", E / "docent/tema.md", "--veu", "piper", "--dades", dades, "-o", D / "p.mp4")
        ex(sys.executable, E / "revisa/semafor.py", D / "p.mp4", D / "p.srt")
        return f"({float(sonda(D / 'p.mp4')):.0f} s)"

    @prova("L4 · Whisper transcriu el català i en surten subtítols")
    def _():
        ex("ffmpeg", "-v", "error", "-y", "-i", D / "p.mp4", "-ar", 16000, "-ac", 1, D / "p.wav")
        t0 = time.time()
        ex("whisper-cli", "-m", os.environ["WHISPER_MODEL"], "-l", "ca", "-osrt", "-of", D / "w", D / "p.wav")
        t = (D / "w.srt").read_text()
        print("   " + " / ".join(l for l in t.splitlines() if l and "-->" not in l and not l.isdigit()))
        assert len(re.findall("-->", t)) >= 3 and re.search("com+utador", t.lower())
        return f"({time.time() - t0:.0f} s)"

    if os.environ.get("DESA"):      # per actualitzar els vídeos del web
        shutil.copy(D / "p.mp4", os.environ["DESA"])

    @prova("Docents · Playwright grava un web amb capítols")
    def _():
        w = subprocess.Popen([sys.executable, E / "servei/web.py", "tancat"])
        try:
            time.sleep(1)
            ex(sys.executable, E / "docent/panell.py", D / "panell.webm")
            if os.environ.get("DESA"):
                shutil.copy(D / "panell.webm", os.environ["DESA"])
            text = "".join(revisa._llegeix(f) for f in fotos(D / "panell.webm", 2))
            assert "Prohibit" in text and "portada" in text.lower(), text
        finally:
            w.terminate()


def sonda(f):
    return ex("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f)


def retol(f):
    """El que diu la cantonada de dalt a la dreta."""
    ex("ffmpeg", "-v", "error", "-y", "-ss", 2, "-i", f, "-vf", "crop=640:90:iw-640:20,scale=1920:-2,format=gray,negate", "-frames:v", 1, D / "r.png")
    return revisa._llegeix(D / "r.png")


def fotos(f, fps):
    d = pathlib.Path(tempfile.mkdtemp(dir=D))
    nega = ",negate" if revisa._fosc(str(f)) else ""
    ex("ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={fps},scale=1920:-2,format=gray{nega}", d / "%04d.png")
    return sorted(d.glob("*.png"))


(ia if sys.argv[1:] == ["ia"] else curs)()
shutil.rmtree(D, ignore_errors=True)
print(f"\n{sum(resultats)} de {len(resultats)}")
sys.exit(not all(resultats))
