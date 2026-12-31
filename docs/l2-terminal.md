# L2 · El terminal

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Per al terminal no cal gravar la pantalla. **VHS** executa un guió i en fa el vídeo: si t'equivoques, corregeixes una línia. **asciinema** grava el que tecleges de debò, com a text.

| | VHS | asciinema |
| --- | --- | --- |
| Què en surt | MP4, GIF o WebM | Un fitxer de text (`.cast`) |
| Com es fa | Escrius el guió i el fa la màquina | Tecleges tu |
| Va bé per a | Demos que has de repetir o actualitzar | Ensenyar com has treballat de debò |
| S'hi poden buscar claus? | Al guió, sí; al vídeo, amb OCR | Sí, és text |

## Instal·lar VHS

Ubuntu no el porta. Es baixa del projecte i es comprova l'empremta abans d'instal·lar-lo:

```bash
curl -LO https://github.com/charmbracelet/vhs/releases/download/v2.0.1/vhs_2.0.1_amd64.deb
echo "baff563efa176cc17ad76fd03979b308c908efa749723e914a7810feff2a2f76  vhs_2.0.1_amd64.deb" | sha256sum -c
sudo apt install ./vhs_2.0.1_amd64.deb
```

## El guió

Aquest ha fet el vídeo de la portada. Fa servir un [web de joguina](https://github.com/diegogonzalez48/Demos-Segures/blob/main/exemples/servei/web.py) que només escolta al teu equip.

```bash
cd exemples/servei
vhs demo.tape
```

```text title="demo.tape"
--8<-- "exemples/servei/demo.tape"
```

- `Type` escriu, `Enter` executa i `Sleep` deixa temps per **llegir**.
- `Wait+Screen /Prohibit/` espera que surti aquell text. Si no surt, la gravació **falla**: la teva demo és també una prova.
- `Hide` i `Show` amaguen la preparació.

!!! danger "🔒 `Hide` amaga del vídeo, no del fitxer"
    El que escrius entre `Hide` i `Show` no es veu al vídeo, però és al `.tape`, que probablement pujaràs a Git. Cap clau, tampoc allà.

!!! danger "🔒 Dues ordres de VHS que no necessites"
    `vhs publish` puja el resultat a un servidor públic. `vhs serve` obre un servidor SSH que executa el que li enviïn i, si no li dius quines claus accepta, les accepta totes.

## Gravar de debò amb asciinema

```bash
asciinema rec -i 2 sessio.cast        # -i 2: les pauses llargues es queden en dos segons
exit                                  # o Ctrl+D, per acabar
asciinema play sessio.cast
python3 ../revisa/revisa.py sessio.cast
```

`asciinema upload` ho publica a internet. Per lliurar-ho, n'hi ha prou amb el fitxer.

## Prova-ho

Canvia el guió perquè hi hagi un cinquè pas: entrar a `/admin` **amb** la clau (`curl -H "X-Clau: …"`), sense que la clau es vegi al vídeo ni al `.tape`.

??? tip "Pista"
    El web la llegeix de la variable `CLAU_ADMIN`. Fes que ja existeixi **abans** d'executar `vhs`: el terminal que obre hereta el teu entorn. Al vídeo es veurà `$CLAU_ADMIN`, no el valor.

??? success "Solució"
    ```bash
    CLAU_ADMIN=$(openssl rand -hex 8); export CLAU_ADMIN
    vhs demo.tape
    ```
    I al guió, abans de l'últim `Hide`:
    ```text
    Type 'curl -s -H "X-Clau: $CLAU_ADMIN" localhost:8090/admin'
    Enter
    Wait+Screen /Tauler/
    Sleep 2s
    ```

## Comprova què has après

??? question "Una demo feta amb VHS, és «de mentida»?"
    No: les ordres s'executen de debò. Però amb `Hide` es poden amagar coses, així que el `.tape` s'ha de lliurar amb el vídeo. Qui corregeix el pot tornar a executar.

??? question "Quan triaries asciinema?"
    Quan el que importa és el procés: una diagnosi, una investigació. Amb els dubtes i les ordres que no han anat bé.
