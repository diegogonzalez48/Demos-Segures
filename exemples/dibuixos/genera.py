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


def gravo():
    d = Dibuix("amb-que-ho-gravo", 440, "Amb què ho gravo?",
        "Quatre casos: una sortida curta es copia com a text; una sola dada, amb una captura; el terminal, amb VHS o asciinema; "
        "i les finestres, amb OBS.")
    casos = (("Una sortida curta", "que es llegeix d'un cop", "Text", "Es pot cercar i copiar", TEAL, TEAL_C),
             ("Una sola dada", "en una pantalla", "Captura", "Amb una fletxa", BLAU, BLAU_C),
             ("Ordres al terminal", "que triguen o tenen ordre", "VHS o asciinema", "Repetible, o tal com ha anat", LILA, LILA_C),
             ("Finestres i Windows", "o una màquina virtual", "OBS", "Grava la finestra, no la pantalla", TARONJA, TARONJA_C))
    d.text(28, 76, "Què vull ensenyar?", 15, SUAU, "start", 600); d.text(440, 76, "Fes-ho amb…", 15, SUAU, "start", 600)
    for i, (a, b, eina, per, c, f) in enumerate(casos):
        y = 90 + i * 82
        d.caixa(28, y, 330, 68, GRIS_C, VORA, 10)
        d.text(46, y + 29, a, 17, TINTA, "start", 700); d.text(46, y + 52, b, 15, SUAU, "start")
        d.linia([(364, y + 34), (432, y + 34)], c, 3, fletxa=True)
        d.caixa(440, y, 332, 68, f, c, 10)
        d.text(458, y + 29, eina, 17, c, "start", 700); d.text(458, y + 52, per, 15, anc="start")
    return d


def finestra():
    d = Dibuix("finestra-o-pantalla", 400, "Grava la finestra, no la pantalla",
        "A l'esquerra, la pantalla sencera: s'hi colen una notificació, les pestanyes i els fitxers de l'escriptori. "
        "A la dreta, només la finestra de la demo.")
    for x, nom, c in ((28, "Pantalla sencera", VERMELL), (416, "Només la finestra", TEAL)):
        d.text(x, 78, nom, 17, c, "start", 700)
        d.caixa(x, 92, 356, 210, GRIS_C if c == VERMELL else FONS, c, 10, 3, "" if c == VERMELL else "7 6")
    d.caixa(108, 134, 196, 116, "#1e1e2e", TINTA, 8); d.text(122, 164, "$ curl web01", 15, "#ffffff", "start", mono=True)
    d.text(122, 190, "HTTP 200", 15, "#a5d6a7", "start", mono=True)
    d.caixa(212, 100, 164, 42, FONS, VERMELL, 6, 2); d.text(222, 118, "Missatge nou", 13, VERMELL, "start", 700)
    d.text(222, 135, "«T'he enviat la clau»", 13, anc="start")
    for i, s in enumerate(("notes.xlsx", "claus.txt")):
        d.caixa(40, 152 + i * 50, 60, 24, FONS, VERMELL, 4, 1.5); d.text(70, 192 + i * 50, s, 12, VERMELL)
    d.caixa(28, 268, 356, 34, "#dfe6e8", VERMELL, 8, 1.5); d.text(40, 290, "Correu · Banc · Moodle 2n ASIX", 14, VERMELL, "start", 600)
    d.caixa(446, 116, 296, 162, "#1e1e2e", TINTA, 8); d.text(466, 164, "$ curl web01", 20, "#ffffff", "start", mono=True)
    d.text(466, 200, "HTTP 200", 20, "#a5d6a7", "start", mono=True)
    d.caixa(28, 322, 356, 56, VERMELL_C, VERMELL, 8); d.text(44, 346, "Quatre fuites per tapar", 16, VERMELL, "start", 700)
    d.text(44, 367, "i el text surt petit", 15, anc="start")
    d.caixa(416, 322, 356, 56, TEAL_C, TEAL, 8); d.text(432, 346, "El que no es grava, no s'ha de tapar", 16, TEAL, "start", 700)
    d.text(432, 367, "i el text surt gran", 15, anc="start")
    return d


def tapar():
    d = Dibuix("borros-o-solid", 330, "Borrós o rectangle sòlid?",
        "Un text pixelat encara conserva la forma de les lletres i de vegades es pot reconstruir. Un rectangle sòlid no conserva res. "
        "En tots dos casos, la clau s'ha de canviar.")
    tons = ("#8a979c", "#c3d0d4", "#5d7079", "#e3eaec", "#a9b7bc", "#48606a", "#d5dee1")
    for x, nom, c in ((28, "Pixelat o borrós", VERMELL), (416, "Rectangle sòlid", TEAL)):
        d.caixa(x, 66, 356, 168, VERMELL_C if c == VERMELL else TEAL_C, c, 12)
        d.text(x + 18, 96, nom, 17, c, "start", 700); d.text(x + 18, 138, "CLAU =", 18, anc="start", mono=True)
    for i in range(18):
        for j in range(3):
            d._(f'<rect x="{124 + i * 13}" y="{118 + j * 9}" width="13" height="9" fill="{tons[(i * 3 + j * 5 + i * j) % 7]}"/>')
    d.caixa(512, 118, 234, 27, "#000000", "#000000", 0)
    d.text(46, 182, "La forma de les lletres hi és.", 15, anc="start"); d.text(46, 206, "De vegades es pot reconstruir.", 15, anc="start")
    d.text(434, 182, "No en queda res.", 15, anc="start"); d.text(434, 206, "Comprova'n el primer i l'últim segon.", 15, anc="start")
    d.caixa(28, 254, 744, 50, GRIS_C, VORA, 8)
    d.text(44, 285, "En tots dos casos: si la clau era de debò, canvia-la. Tapar no la desfà.", 16, anc="start", pes=600)
    return d


def veu():
    d = Dibuix("on-va-la-veu", 420, "On van la teva veu i la teva cara?",
        "Amb eines locals, el guió i la veu no surten del teu equip. Amb un servei al núvol, arriben a una empresa, i has de saber si "
        "entrena amb el que hi puges, on ho desa i com s'esborra.")
    d.caixa(28, 66, 744, 132, TEAL_C, TEAL, 12); d.text(46, 94, "Al teu equip", 17, TEAL, "start", 700)
    for x, s in ((46, "Guió i veu"), (296, "Marp, Piper, FFmpeg"), (576, "Vídeo")):
        w = {46: 170, 296: 200, 576: 178}[x]
        d.caixa(x, 108, w, 44, FONS, TEAL, 8); d.text(x + w / 2, 136, s, 16, pes=600)
    d.linia([(220, 130), (290, 130)], TEAL, 3, fletxa=True); d.linia([(500, 130), (570, 130)], TEAL, 3, fletxa=True)
    d.text(46, 182, "Res no surt. Pots tornar-ho a fer d'aquí a dos anys.", 15, anc="start")
    d.caixa(28, 214, 744, 182, TARONJA_C, TARONJA, 12); d.text(46, 242, "Al núvol", 17, TARONJA, "start", 700)
    for x, s in ((46, "Guió, veu i cara"), (576, "Vídeo")):
        w = {46: 170, 576: 178}[x]
        d.caixa(x, 256, w, 44, FONS, TARONJA, 8); d.text(x + w / 2, 284, s, 16, pes=600)
    d.nuvol(396, 276, TARONJA); d.text(396, 283, "empresa", 14, pes=600)
    d.linia([(220, 278), (352, 278)], TARONJA, 3, fletxa=True); d.linia([(442, 278), (570, 278)], TARONJA, 3, fletxa=True)
    d.text(46, 334, "Tres preguntes abans de pujar res:", 15, TARONJA, "start", 700)
    d.text(46, 358, "Hi entrena?  ·  On ho desa?  ·  Quina edat demana?", 16, anc="start", pes=600)
    d.text(46, 382, "La veu i la cara no es poden canviar com una contrasenya.", 15, anc="start")
    return d


def editor():
    d = Dibuix("quin-editor", 522, "Quin editor em convé?",
        "Cinc casos: apunts a vídeo, amb narra.py; retallar amb ratolí, amb Shotcut; vídeos amb diverses pistes, amb Kdenlive; muntatge "
        "seriós sense pagar, amb DaVinci Resolve; i molts vídeos amb ajuda de la IA, amb DaVinci Studio o Premiere.")
    casos = (("Diapositives amb veu", "i poc temps", "narra.py · lliure", "Una ordre i ja està", TEAL, TEAL_C),
             ("Retallar i subtitular", "amb ratolí", "Shotcut · lliure", "El més senzill d'aprendre", TEAL, TEAL_C),
             ("Diverses pistes i capes", "a qualsevol sistema", "Kdenlive · lliure", "Més eines, més per aprendre", TEAL, TEAL_C),
             ("Color, so i efectes", "amb Windows o Mac i bona gràfica", "DaVinci Resolve · gratuït", "Potent, però no és lliure", BLAU, BLAU_C),
             ("Molts vídeos, i vols", "que la IA t'ajudi a muntar", "DaVinci Studio o Premiere", "De pagament", TARONJA, TARONJA_C))
    d.text(28, 76, "Què vull fer?", 15, SUAU, "start", 600); d.text(440, 76, "Comença per…", 15, SUAU, "start", 600)
    for i, (a, b, eina, per, c, f) in enumerate(casos):
        y = 90 + i * 82
        d.caixa(28, y, 330, 68, GRIS_C, VORA, 10)
        d.text(46, y + 29, a, 17, TINTA, "start", 700); d.text(46, y + 52, b, 15, SUAU, "start")
        d.linia([(364, y + 34), (432, y + 34)], c, 3, fletxa=True)
        d.caixa(440, y, 332, 68, f, c, 10)
        d.text(458, y + 29, eina, 17, c, "start", 700); d.text(458, y + 52, per, 15, anc="start")
    return d


def youtuber():
    d = Dibuix("com-un-youtuber", 400, "D'on surt un vídeo professional",
        "Sis passos en ordre: idea i promesa, guió, gravar amb bon so i bona llum, muntar, miniatura i títol, publicar i mirar dades. "
        "A sota, el que no canvia: cap dada d'alumnes, comprovar cada ordre i dir que hi ha IA.")
    passos = (("Idea", "Una promesa", "en una frase", TEAL, TEAL_C), ("Guió", "Ganxo, prova", "i resum", TEAL, TEAL_C),
              ("Gravar", "Primer el so,", "després la llum", BLAU, BLAU_C), ("Muntar", "Treure el que", "no explica res", LILA, LILA_C),
              ("Portada", "Miniatura i títol", "que diuen veritat", TARONJA, TARONJA_C), ("Publicar", "Capítols, subtítols", "i mirar dades", TARONJA, TARONJA_C))
    for i, (nom, a, b, c, f) in enumerate(passos):
        x, y = 28 + (i % 3) * 252, 70 + (i // 3) * 118
        d.caixa(x, y, 240, 100, f, c, 12); d.numero(x + 26, y + 28, i + 1, c); d.text(x + 48, y + 34, nom, 18, c, "start", 700)
        d.text(x + 18, y + 62, a, 15, anc="start"); d.text(x + 18, y + 83, b, 15, anc="start")
    d.caixa(28, 312, 744, 66, GRIS_C, VORA, 10)
    d.text(46, 338, "El que no canvia, per professional que sigui:", 15, VERMELL, "start", 700)
    d.text(46, 362, "Cap dada d'alumnes  ·  Cada ordre, provada  ·  Si hi ha IA, es diu", 15, anc="start", pes=600)
    return d


out = pathlib.Path(__file__).resolve().parents[2] / "docs/assets"
out.mkdir(parents=True, exist_ok=True)
for f in (guio, fuites, esquema_mal, esquema_be, docent, gravo, finestra, tapar, veu, editor, youtuber):
    d = f()
    (out / f"{d.nom}.svg").write_text(d.svg(), encoding="utf-8")
