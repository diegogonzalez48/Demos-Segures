# Lab 2 · La demo del teu servei

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

**2 hores, individual.** Tria una cosa que ja funcioni d'un altre mòdul i demostra-la en 90 segons. No es munta res de nou.

Algunes idees: una regla de tallafocs (0378), una VLAN aïllada (0370), una zona DNS (0375), una còpia que es recupera (0369), un permís que ara es denega (0374), una injecció que ja no entra (C037).

## Lliurament

| Fitxer | Què és |
| --- | --- |
| `guio.md` | Les cinc línies de la [L0](../l0-que.md) |
| `demo.mp4` | 90 segons com a màxim, amb veu o text |
| `subtitols.srt` | Corregits per tu |
| `demo.tape` o `sessio.cast` | Si és de terminal, perquè es pugui comprovar |
| `esquema.svg` | Si hi ha més d'un equip |

## Passos

1. **Guió** (20 min). Ensenya'l a un company abans de gravar.
2. **Preparar** (15 min). La llista de la [L1](../l1-pantalla.md) i una instantània.
3. **Gravar** (30 min). Tres intents com a màxim. El tercer és bo.
4. **Muntar i subtitular** (30 min).
5. **Comprovar** (10 min):

    ```bash
    python3 exemples/revisa/semafor.py demo.mp4 subtitols.srt
    python3 exemples/revisa/revisa.py guio.md subtitols.srt demo.tape
    ```

6. **Canvi de parella** (15 min). El teu company intenta contestar, només amb el vídeo: què es demostrava? T'ho creus? Què faltaria?

## Rúbrica (proposta)

| Aspecte | Excel·lent | Suficient | Insuficient |
| --- | --- | --- | --- |
| **La prova** (40 %) | Abans i després amb la mateixa ordre, un intent que falla i una cosa que continua anant | Es veu el resultat, falta el contrast | S'ha de creure |
| **Es pot repetir** (20 %) | Amb el que s'ha lliurat, un altre ho reprodueix | Hi falta algun pas | No es pot |
| **Seguretat** (25 %) | Cap fuita | Una de menor, ja corregida | Una clau o una dada personal |
| **S'entén** (15 %) | Subtítols correctes, es llegeix al mòbil | Alguna part no es llegeix | No se segueix |

**No puntuen:** les transicions, la música, sortir en càmera, l'accent ni el micròfon.
