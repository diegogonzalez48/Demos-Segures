"""Dibuixos de Demos segures: python3 exemples/dibuixos/genera.py  ->  docs/assets/*.svg"""
import pathlib
from estil import *


def guio():
    d = Dibuix("guio-90", 330, "Una demo en 90 segons",
        "Cinc parts: què vull demostrar, 10 segons; abans, 20; el canvi, 25; després, 20; i la prova que ha de fallar, 15.")
    parts = (("Què", 10, "Una frase", TEAL), ("Abans", 20, "El problema, vist", VERMELL), ("Canvi", 25, "Només el que importa", LILA),
             ("Després", 20, "La mateixa ordre", BLAU), ("I si…?", 15, "El que ha de fallar", TARONJA))
    x, t = 28, 0
    for i, (nom, s, que, c) in enumerate(parts):
        w = s * 744 / 90
        d.caixa(x + 1, 74, w - 2, 82, c, c, 6)
        d.text(x + w / 2, 109, nom, 17, "#ffffff", pes=700); d.text(x + w / 2, 134, f"{s} s", 15, "#ffffff")
        y = 204 if i % 2 == 0 else 238
        d.linia([(x + w / 2, 158), (x + w / 2, y - 16)], c, 2)
        d.text(max(x + w / 2, 70), y, que, 15, c, pes=600)
        d.text(x, 176, f"{t}", 13, SUAU, "start") if i else None
        x += w; t += s
    d.caixa(28, 262, 744, 46, GRIS_C, VORA, 8)
    d.text(44, 290, "«Abans» i «després» amb la mateixa ordre: si no, ningú sap què ha canviat.", 15, anc="start")
    return d


def fuites():
    d = Dibuix("on-son-fuites", 470, "Un vídeo té quatre llocs per on s'escapa",
        "Una fuita pot ser a la imatge, al so, als subtítols o a les metadades del fitxer. També al guió que genera el vídeo.")
    d.caixa(250, 84, 300, 190, "#1e1e2e", TINTA, 12, 2)
    for i, (s, c) in enumerate((("$ cat .env", "#ffffff"), ("API_KEY=demo_9f2b…", "#ffb4ab"), ("$ clear", "#ffffff"))):
        d.text(270, 124 + i * 30, s, 16, c, "start", mono=True)
    d.caixa(270, 232, 260, 28, "#000000", "#000000", 4); d.text(400, 251, "«la contrasenya és…»", 14, "#ffffff")
    llocs = ((28, 84, "1", "Imatge", "Ordres, .env, IP,", "notificacions, pestanyes", VERMELL, VERMELL_C),
             (28, 194, "2", "So", "Dir en veu alta una clau", "o el nom d'algú", TARONJA, TARONJA_C),
             (564, 84, "3", "Subtítols", "Són un fitxer de text", "a part: es poden copiar", LILA, LILA_C),
             (564, 194, "4", "Metadades", "Autor, títol i la ruta", "del teu escriptori", BLAU, BLAU_C))
    for x, y, n, nom, a, b, c, f in llocs:
        d.caixa(x, y, 208, 90, f, c, 10); d.numero(x + 24, y + 26, n, c)
        d.text(x + 46, y + 32, nom, 17, c, "start", 700); d.text(x + 14, y + 58, a, 14, anc="start"); d.text(x + 14, y + 78, b, 14, anc="start")
    d.caixa(28, 316, 744, 126, GRIS_C, VORA, 10)
    d.text(48, 348, "I si ja l'has publicat?", 17, TEAL, "start", 700)
    d.numero(62, 378, "1"); d.text(84, 384, "Canvia la clau. Ara. Tapar-la no serveix: ja l'han pogut copiar.", 15, anc="start")
    d.numero(62, 414, "2"); d.text(84, 420, "Després, retira el vídeo i torna'l a gravar.", 15, anc="start")
    return d


def esquema_mal():
    d = Dibuix("esquema-abans", 330, "Abans: què s'hi entén?",
        "Un esquema difícil de llegir: caixes iguals, línies que es creuen, sense adreces ni zones.")
    punts = {"FW": (400, 92), "SRV1": (130, 150), "Web": (170, 270), "PC": (620, 130), "Internet": (560, 270)}
    for a, b in (("FW", "Web"), ("SRV1", "PC"), ("SRV1", "FW"), ("Internet", "FW"), ("PC", "Web"), ("PC", "FW")):
        d.linia([punts[a], punts[b]], "#8a979c", 2)
    for n, (x, y) in punts.items():
        d.caixa(x - 52, y - 20, 104, 40, FONS, TINTA, 2); d.text(x, y + 6, n, 16)
    return d


def esquema_be():
    d = Dibuix("esquema-despres", 430, "Després: la mateixa xarxa",
        "La mateixa xarxa per zones: Internet, tallafocs, DMZ amb el web públic i xarxa interna amb servidors i ordinadors.")
    d.nuvol(94, 178); d.text(92, 184, "Internet", 14, pes=600)
    d.linia([(136, 180), (236, 180)], TINTA, 3); d.linia([(264, 180), (340, 180), (340, 122), (440, 122)], TARONJA, 3)
    d.linia([(264, 180), (340, 180), (340, 290), (440, 290)], BLAU, 3)
    d.encaminador(250, 180); d.text(250, 228, "fw01", 16, pes=700); d.text(250, 248, "Tallafocs", 14, SUAU)
    d.caixa(400, 64, 372, 118, TARONJA_C, TARONJA, 12); d.text(416, 88, "DMZ · 172.16.0.0/24", 15, TARONJA, "start", 700)
    d.linia([(400, 122), (470, 122)], TARONJA, 3)
    d.servidor(494, 130, TARONJA); d.text(530, 126, "web01", 15, anc="start", pes=700); d.text(530, 147, "172.16.0.10", 14, anc="start", mono=True)
    d.caixa(400, 200, 372, 176, BLAU_C, BLAU, 12); d.text(416, 224, "Interna · 192.168.10.0/24", 15, BLAU, "start", 700)
    d.linia([(400, 290), (450, 290)], BLAU, 3); d.linia([(450, 262), (450, 334)], BLAU, 3)
    d.linia([(450, 262), (476, 262)], BLAU, 3); d.linia([(450, 334), (476, 334)], BLAU, 3)
    d.servidor(498, 266, BLAU); d.text(534, 262, "srv01", 15, anc="start", pes=700); d.text(534, 283, "192.168.10.10", 14, anc="start", mono=True)
    d.pc(498, 336, BLAU); d.text(534, 334, "pc01", 15, anc="start", pes=700); d.text(534, 355, "192.168.10.20", 14, anc="start", mono=True)
    d.text(28, 408, "Zones, noms, adreces i un color per a cada xarxa. Cap línia es creua.", 15, anc="start")
    return d


def docent():
    d = Dibuix("ia-docents", 400, "La IA proposa, tu respons",
        "Quatre passos: tu poses el tema i les fonts, la IA fa l'esborrany del guió, tu el corregeixes, i les eines locals en fan el vídeo. "
        "Abans de publicar, el tornes a mirar sencer.")
    passos = ((28, "Tu", "Tema i apunts", "sense dades", "de ningú", TEAL, TEAL_C), (218, "IA", "Esborrany", "del guió i de", "les diapositives", LILA, LILA_C),
              (408, "Tu", "Corregeixes", "ordres, dades", "i exemples", TEAL, TEAL_C), (598, "Eines", "Vídeo, veu", "i subtítols,", "al teu equip", BLAU, BLAU_C))
    for i, (x, qui, a, b, c, col, f) in enumerate(passos):
        d.caixa(x, 74, 174, 142, f, col, 12); d.numero(x + 26, 102, i + 1, col); d.text(x + 48, 108, qui, 18, col, "start", 700)
        for k, s in enumerate((a, b, c)): d.text(x + 16, 146 + k * 24, s, 16, anc="start")
        if i < 3: d.linia([(x + 175, 145), (x + 189, 145)], TINTA, 3)
    d.linia([(685, 218), (685, 262)], TINTA, 3, fletxa=True)
    d.caixa(28, 264, 744, 108, TEAL_C, TEAL, 12, 2.5); d.numero(58, 294, 5)
    d.text(82, 300, "Tu: el mires sencer abans de publicar-lo", 18, TEAL, "start", 700)
    d.text(82, 330, "És cert? Funciona l'ordre? S'hi escapa res? Diu que la veu és sintètica?", 16, anc="start")
    d.text(82, 356, "Si no ho has mirat tu, no es publica.", 16, anc="start", pes=600)
    return d


out = pathlib.Path(__file__).resolve().parents[2] / "docs/assets"
out.mkdir(parents=True, exist_ok=True)
for f in (guio, fuites, esquema_mal, esquema_be, docent):
    d = f()
    (out / f"{d.nom}.svg").write_text(d.svg(), encoding="utf-8")
