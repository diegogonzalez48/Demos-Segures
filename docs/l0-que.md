# L0 · Què vull demostrar?

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una demo respon **una** pregunta. Si no la pots escriure en una frase, encara no pots gravar.

## Ensenyar no és demostrar

| Això ensenya | Això demostra |
| --- | --- |
| «Aquí tenim el tallafocs» | «Des dels convidats no s'arriba al servidor. Mireu-ho» |
| «He configurat les còpies» | «Esborro el fitxer. El recupero. És igual que abans» |
| «El servei està actiu» (`active (running)`) | «Des d'un altre equip, el web contesta» |

A l'esquerra has de creure el que diu qui parla. A la dreta, no cal.

## El guió de 90 segons

<figure markdown="span">
  ![Una demo en cinc parts: què, abans, canvi, després i què ha de fallar](assets/guio-90.svg){ width="800" }
</figure>

1. **Què.** «Vull demostrar que l'administració ja no és pública.»
2. **Abans.** El problema, vist. Sense això, el «després» no diu res.
3. **Canvi.** La línia que importa, no tot el fitxer.
4. **Després.** La **mateixa ordre** del principi, amb un resultat diferent.
5. **I si…?** Un intent que **ha de fallar**, i una cosa que ha de continuar funcionant.

!!! tip "La part que gairebé tothom es deixa"
    La cinquena. Un tallafocs que ho bloqueja tot també passa la prova «l'intrús no entra». Cal veure que **qui ha de passar, passa**.

## Prova-ho

Escriu el guió d'una cosa que hagis fet aquesta setmana. Cinc línies, una per part. Llegeix-lo en veu alta amb un cronòmetre: si passes de 90 segons, sobra text, no falta temps.

```text
Què:      ...
Abans:    ordre → el que es veu
Canvi:    ...
Després:  la mateixa ordre → el que es veu ara
I si…?:   ordre → ha de fallar  |  ordre → ha de continuar anant
```

## Quan no cal un vídeo

<figure markdown="span">
  ![Text, captura, terminal o finestra: quina eina per a cada cas](assets/amb-que-ho-gravo.svg){ width="800" }
</figure>

- Una sortida curta i llegible: **copia-la en text**. Es pot cercar, copiar i comprovar.
- Una pantalla amb una sola dada: una **captura**, amb una fletxa.
- Una cosa que es mou, triga o té ordre: ara sí, **vídeo**.

## Comprova què has après

??? question "Un company grava `systemctl status nginx` en verd. Què ha demostrat?"
    Que el procés és viu en aquell equip. No que el web contesti, ni que s'hi arribi des d'un altre lloc, ni que ensenyi el que toca.

??? question "Per què cal repetir la mateixa ordre abans i després?"
    Perquè així només ha canviat una cosa. Si canvies l'ordre, la diferència pot venir de l'ordre.
