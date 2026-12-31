# L1 · Pantalla neta

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Un secret que surt un quart de segon ja ha sortit: qui vulgui posarà pausa. Es prepara **abans** de gravar, perquè després costa molt més.

<figure markdown="span">
  ![Els quatre llocs per on s'escapa informació en un vídeo: imatge, so, subtítols i metadades](assets/on-son-fuites.svg){ width="800" }
</figure>

## Abans de gravar

- [ ] Grava en una **màquina virtual** o amb un usuari nou, amb dades inventades
- [ ] Desactiva les notificacions (a Ubuntu, «No molestis»)
- [ ] Navegador amb un perfil buit: sense preferits, pestanyes ni autocompletar
- [ ] Terminal amb un *prompt* curt, sense el teu nom: `export PS1='$ '`
- [ ] Historial buit en aquesta sessió: `unset HISTFILE; history -c`
- [ ] Lletra grossa. Mira-ho al mòbil: si no ho llegeixes, ningú no ho llegirà
- [ ] Fons d'escriptori llis i carpetes fora de la vista

## Les claus, fora de la línia d'ordres

```bash
mysql -u root -pSecreta              # ✘ es veu al vídeo, a l'historial i amb «ps»
mysql -u root -p                     # ✔ la demana i no l'escriu
read -rs CLAU; export CLAU           # ✔ per a les ordres que la necessiten
```

## Busca-ho abans que un altre

El curs porta un cercador. Mira textos, guions, sessions gravades i **vídeos**: en llegeix quatre imatges per segon.

```bash
python3 exemples/revisa/revisa.py guio.md subtitols.srt
python3 exemples/revisa/revisa.py demo.mp4
```

```text
demo.mp4: 2 coses per mirar
      0:10.25  contrasenya o clau         API KEY…
    metadades  artist                     marta…
```

!!! danger "🔒 No ho troba tot"
    No reconeix una cara, el que dius en veu alta, la lletra petita ni un client real. És una xarxa de seguretat, no un permís. **Mira't el vídeo sencer, un cop sense so i un cop només escoltant.**

## Les altres persones

- Si hi surt la cara, la veu o el nom d'algú, cal que hi estigui **d'acord** i que sàpiga on es publicarà. Si és menor, demana al centre com es fa.
- No cal que hi surtis tu. La veu és suficient; la cara és opcional i no puntua.
- Una pantalla amb dades de clients no es grava. Tapar-la després és arriscat: fes-la amb dades inventades.

## Ja ho he publicat. I ara?

1. **Canvia la clau ara mateix.** Abans que res. Esborrar el vídeo no la desfà: ja la poden tenir copiada.
2. Retira el vídeo.
3. Torna'l a gravar.
4. Si hi sortien dades d'algú, avisa el docent o qui porti la protecció de dades: potser s'ha de notificar. A [Incidents segurs](https://diegogonzalez48.github.io/Incidents-Segurs/) tens el procediment.

## Comprova què has après

??? question "He desenfocat la contrasenya. N'hi ha prou?"
    No. Un text desenfocat o pixelat de vegades es pot reconstruir. Fes servir un rectangle **sòlid**. I, si la clau era de debò, canvia-la igualment.

??? question "Al vídeo no es veu cap nom. On pot ser?"
    A les metadades: autor, títol o la ruta del fitxer original. `ffprobe demo.mp4` les ensenya, i en exportar es poden treure ([L4](l4-muntatge.md)).
