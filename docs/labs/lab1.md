# Lab 1 · La gravació que ensenya massa

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

**60 minuts, en parelles.** La Marta ha lliurat aquesta demo de la botiga d'`empresa.lab`. Vint-i-cinc segons, subtítols, tot correcte. Abans de penjar-la, li dones un cop d'ull.

<video controls muted playsinline width="100%" src="../assets/dolenta.mp4"></video>

El fitxer és a `exemples/lab1/dolenta.mp4`. Tot és inventat.

## 1. A ull (15 min)

Mira-la dues vegades, sense eines. Apunta què s'escapa, a quin segon i a **qui** perjudica. Quantes en trobeu?

## 2. Amb calma (20 min)

```bash
mpv exemples/lab1/dolenta.mp4                    # espai: pausa · punt i coma: imatge a imatge
ffprobe exemples/lab1/dolenta.mp4                # metadades
ffmpeg -i exemples/lab1/dolenta.mp4 -map 0:s:0 subtitols.srt
python3 exemples/revisa/revisa.py exemples/lab1/dolenta.mp4
```

Ompliu la taula:

| On | Segon | Què | A qui perjudica | Què cal fer |
| --- | --- | --- | --- | --- |
| | | | | |

## 3. Decidir (25 min)

1. Es pot salvar retallant i tapant? Val la pena?
2. El vídeo ja fa dues hores que és a YouTube. **Per ordre**, què feu?
3. Escriviu tres línies a la Marta. Que li serveixin, sense fer-la sentir malament.

??? tip "Pista: n'hi ha onze"
    Sis a la imatge, dues als subtítols i tres a les metadades. La que gairebé ningú no veu dura un terç de segon, cap al segon 10.

??? success "Solució"
    | On | Què | Què cal fer |
    | --- | --- | --- |
    | 0:01 | Correu personal | Treure'l |
    | 0:04 | Contrasenya de la base de dades, a l'ordre | **Canviar-la** |
    | 0:10 | Clau d'una API en un `.env` que s'esborra de seguida | **Revocar-la** |
    | 0:12 | Adreça IP pública del servidor | Tapar-la; valorar què hi ha obert |
    | 0:15 | Contrasenya de l'administrador, a l'historial | **Canviar-la** |
    | 0:19 | El començament d'una clau SSH privada | **Generar-ne una de nova** i treure l'antiga dels servidors. El tros que es veu no és la clau sencera, però no saps què més s'ha vist |
    | Subtítols | La contrasenya, dita i «la de sempre» | Canviar-la **a tot arreu** on es faci servir |
    | Subtítols | Telèfon | Treure'l |
    | Metadades | Títol amb nom i curs, autor, i ruta de l'escriptori | Exportar sense metadades |

    **Salvar-la?** No. Quan hi ha tantes coses per tapar, regravar és més ràpid i segur.

    **Ordre, si ja és pública:** 1) canviar contrasenyes i claus; 2) retirar el vídeo; 3) mirar als registres si algú les ha fet servir; 4) avisar qui toqui; 5) regravar. Retirar-lo primer sembla lògic, però mentrestant les claus continuen obrint.

    `revisa.py` ha trobat les onze perquè són lletres grans sobre un fons llis. **No** hauria trobat una cara, un nom dit en veu alta ni un client real en una taula.

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Fuites trobades i situades | 30 % |
| **Què cal fer amb cadascuna**: distingeix tapar de canviar | 40 % |
| Ordre de la resposta | 20 % |
| Missatge a la Marta | 10 % |
