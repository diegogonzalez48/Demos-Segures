#!/usr/bin/env python3
"""Grava un recorregut per un web amb títols de capítol i els clics marcats (Playwright 1.59 o posterior).

    python3 ../servei/web.py tancat &       # el web de joguina
    python3 panell.py panell.webm

És el mateix guió cada vegada: si el web canvia, el tornes a executar i tens el vídeo nou.
"""
import os
import sys

from playwright.sync_api import sync_playwright

BASE = os.environ.get("BASE", "http://localhost:8080")
if not BASE.startswith(("http://localhost:", "http://127.0.0.1:")):
    sys.exit("Aquest exemple només grava webs del teu equip.")

with sync_playwright() as p:
    navegador = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
    pagina = navegador.new_page(viewport={"width": 1280, "height": 720})
    pagina.screencast.start(path=sys.argv[1] if len(sys.argv) > 1 else "panell.webm")
    pagina.screencast.show_actions()
    for capitol, cami in (("1. La portada, oberta a tothom", "/"), ("2. L'administració, tancada", "/admin")):
        pagina.screencast.show_chapter(capitol, duration=1500)
        pagina.goto(BASE + cami)
        pagina.wait_for_timeout(2000)
    pagina.screencast.stop()
    navegador.close()
