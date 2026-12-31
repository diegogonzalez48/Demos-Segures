# L5 · L'esquema de la meva xarxa

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Un bon esquema es dibuixa per a algú que **no** coneix la teva xarxa. Si l'has d'explicar cinc minuts, encara no està acabat.

<figure markdown="span">
  ![Esquema confús: caixes iguals i línies que es creuen](assets/esquema-abans.svg){ width="700" }
</figure>

<figure markdown="span">
  ![La mateixa xarxa, per zones, amb noms i adreces](assets/esquema-despres.svg){ width="700" }
</figure>

## Què ha canviat

1. **Zones**, no caixes soltes: qui és dins, qui és fora i qui és al mig.
2. **Un sentit**: d'esquerra a dreta, de fora cap a dins.
3. **Nom i adreça** a cada equip. «Servidor» no és un nom.
4. **Un color per zona**, i la zona també porta el nom escrit: no tothom distingeix els colors.
5. **Cap línia es creua.** Si se'n creuen, mou les caixes.

## Dos esquemes millor que un

- El **físic**: cables, commutadors, ports.
- El **lògic**: subxarxes, VLAN i serveis.

Barrejar-los és el motiu habitual que un esquema no s'entengui.

## Amb què

| Eina | Va bé per a | Compte amb |
| --- | --- | --- |
| [draw.io d'escriptori](https://github.com/jgraph/drawio-desktop/releases) | Fer-ho amb ratolí. Treballa amb fitxers del teu equip | Exporta en SVG, i guarda també l'original |
| [Mermaid](https://mermaid.js.org/) | Diagrames curts escrits com a text, que GitHub ja mostra | Per a xarxes grans, no controles on va cada caixa |
| Paper i foto | L'esborrany. **Comença sempre per aquí** | Que la foto no ensenyi res més |

!!! danger "🔒 Un esquema és informació per a un atacant"
    Les adreces privades inventades del laboratori es poden publicar. L'esquema de l'empresa on fas l'estada, **no**: ni al repositori, ni a la memòria pública, ni al vídeo.

## Prova-ho

Fes l'esquema lògic del teu projecte en paper. Dona'l a algú d'un altre equip, sense explicar-li res, i que et digui: per on s'entra, què és públic i què passaria si caigués el tallafocs. El que no encerti és el que has d'arreglar.

## Comprova què has après

??? question "El teu esquema té vint equips i no es llegeix a la projecció. Què fas?"
    Un de general amb les zones, i un de detall per a la zona de què parles. A la defensa, només el general.
