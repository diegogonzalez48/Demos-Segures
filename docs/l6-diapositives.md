# L6 · Diapositives

<p class="revisio" data-revisio="2026-12-31" data-dies="180">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Amb **Marp** escrius les diapositives en Markdown i una ordre en fa HTML, PDF o PowerPoint. Són text: van a Git, es comparen i ningú no perd una tarda movent caixes.

## Instal·lar

```bash
sudo apt install nodejs npm chromium-browser        # o un Chrome, Edge o Firefox que ja tinguis
npm install --global --prefix ~/.local @marp-team/marp-cli@4.5.1
marp --version
```

Si no troba l'ordre, falta `~/.local/bin` al `PATH`: tanca la sessió i torna a entrar.

## Escriure

```markdown
---
marp: true
paginate: true
---

# El problema

- Tothom és a la mateixa xarxa

<!-- Això no es veu: són les notes del que has de dir. -->

---

# La solució
```

```bash
marp presentacio.md -o presentacio.html          # tecla P: vista de presentador, amb les notes
marp presentacio.md --pdf --allow-local-files    # si hi ha imatges teves
marp presentacio.md --pptx --allow-local-files   # cada diapositiva hi va com a imatge
```

!!! danger "🔒 `--allow-local-files`"
    Deixa que la presentació llegeixi fitxers del teu equip. Fes-ho servir amb les **teves**, no amb una que t'hagin passat.

## La plantilla de la defensa

A `exemples/defensa/defensa.md` n'hi ha una d'onze diapositives, amb el temps de cada una a les notes. Sumen 14 minuts.

```bash
cp -r exemples/defensa la-meva-defensa && cd la-meva-defensa
marp -w defensa.md          # -w: es torna a fer cada vegada que deses
```

## Regles que sí que importen

- **Una idea per diapositiva.** El títol la diu: «El web no cau si es mor un servidor», no «Alta disponibilitat».
- **Llegeix-la des del fons de l'aula.** 30 punts o més.
- Si la diapositiva ho diu tot, sobres tu. Si no diu res sense tu, és bona.
- Codi: **tres línies**, i ressaltada la que importa.

## Comprova què has après

??? question "El tribunal vol la presentació en PowerPoint i editable. Marp serveix?"
    A mitges. El PPTX normal porta imatges. Hi ha `--pptx-editable`, però és experimental i necessita LibreOffice. Si algú l'ha d'editar, fes-la amb Impress o PowerPoint des del principi.
