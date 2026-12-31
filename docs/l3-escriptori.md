# L3 · L'escriptori

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Per a finestres, Windows i màquines virtuals: **OBS Studio**. Grava **la finestra**, no la pantalla sencera: el que no es grava no s'ha de tapar.

<figure markdown="span">
  ![A la pantalla sencera s'hi colen una notificació, pestanyes i fitxers; a la finestra, no](assets/finestra-o-pantalla.svg){ width="800" }
</figure>

## Preparar OBS, una vegada

1. Instal·la'l: `sudo apt install obs-studio`, o des d'[obsproject.com](https://obsproject.com/) a Windows. No el busquis a un cercador: n'hi ha hagut còpies falses.
2. A l'assistent, tria **només gravar**, no emetre.
3. **Fonts → + → Captura de finestra**, i tria la de la màquina virtual.
4. Configuració → Vídeo: **1920×1080**, 30 imatges per segon.
5. Configuració → Sortida: format **MKV**. Si l'equip es penja, no ho perds tot. Després es passa a MP4 amb **Fitxer → Converteix les gravacions**.
6. Mesclador d'àudio: silencia «Àudio de l'escriptori» i deixa només el micròfon.

Els noms dels menús poden canviar una mica segons la versió i l'idioma.

!!! tip "Dues escenes i prou"
    **Presentació** (el títol i el que vols demostrar) i **Demo** (la finestra). Assigna una tecla per canviar d'escena i una altra per començar i aturar.

## Grava un assaig de deu segons

Sempre. I mira-te'l:

- [ ] Se sent la veu i no se sent el ventilador
- [ ] Es llegeix el text al mòbil
- [ ] Només es veu la finestra que toca
- [ ] El punter es veu, i no fa voltes

## Màquines virtuals

- Finestra de VirtualBox o Proxmox a **1280×720 o 1920×1080**: si l'escales, el text surt borrós.
- **Treu la barra de títol** si porta noms d'altres màquines.
- Fes una **instantània** just abans. Si la demo surt malament, hi tornes en segons i no has de refer res.

## La veu

- Parla del que **no** es veu: per què, no què. «Ara escric curl» ja es veu.
- Micròfon d'auriculars i una habitació amb cortines: millor que un micròfon car en una aula buida.
- T'has equivocat? Calla dos segons i repeteix la frase. Ho retallaràs en un moment.

!!! danger "🔒 Control remot d'OBS"
    OBS porta un servidor WebSocket per controlar-lo des d'altres programes. Si no el fas servir, deixa'l **desactivat** (Eines → Configuració del servidor WebSocket). Si el fas servir, amb contrasenya.

    Que només hi arribi el teu ordinador no és prou protecció: el navegador també és al teu ordinador. El 2026, una pàgina web
    maliciosa podia executar codi així amb un altre programa ([el cas de Fusion](https://diegogonzalez48.github.io/IA-Segura/maquinari/#maquines-que-es-controlen-des-de-la-ia)).

## Comprova què has après

??? question "Per què gravar la finestra i no la pantalla?"
    Perquè una notificació, una altra pestanya o el nom d'un fitxer no hi poden sortir. És més fàcil no gravar-ho que tapar-ho.

??? question "Per què MKV i no MP4 mentre es grava?"
    Un MP4 a mitges sovint no es pot obrir. Un MKV tallat, sí, fins allà on ha arribat.
