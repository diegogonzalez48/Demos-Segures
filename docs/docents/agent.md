# 3 · Un assistent que treballa per a tu

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Totes les eines del curs són ordres i fitxers de text. Per això un agent (Claude Code, Codex, Gemini CLI…) pot escriure el guió, fer el vídeo, mirar-se'l i corregir-lo. Tu dones l'encàrrec i **aproves**.

!!! danger "Abans: només docents, i amb vistiplau"
    Les Orientacions del Departament diuen que «cal evitar fer ús de la IA agentiva» (OIA-10) i que, si es fa servir, se'n supervisin sempre les accions. Parla-ho amb la direcció. Amb l'alumnat, no.

## L'encàrrec

A `exemples/docent/AGENTS.md` n'hi ha un de preparat. Diu què pot fer, com ha d'escriure i, sobretot, **què no pot fer**.

```markdown
--8<-- "exemples/docent/AGENTS.md"
```

Codex el llegeix sol. Per a Claude Code, crea un `CLAUDE.md` amb una línia: `@AGENTS.md`. Amb altres, digues-li: «llegeix AGENTS.md abans de començar».

## Una sessió

```text
Tu:      Fes un vídeo de tres minuts sobre què és una VLAN, amb els apunts de apunts-vlan.md.
Agent:   [ensenya el guió i les notes, amb dues dades marcades [COMPROVAR]]
Tu:      La segona diapositiva és massa abstracta. Posa-hi l'exemple de la Wi-Fi de convidats.
         La dada del màxim de VLAN és correcta. Endavant.
Agent:   [executa narra.py, revisa.py i semafor.py] Fet: 2 min 48 s. No he provat les ordres d'IOS.
Tu:      [el mires sencer]
```

## On posar els límits

Un text no atura un agent: només l'orienta. El que l'atura de debò és el que **no pot** fer.

| Límit | Com |
| --- | --- |
| Que no toqui res més | Màquina virtual o usuari a part, amb només aquesta carpeta |
| Que no publiqui | Cap credencial de Git, YouTube ni Moodle en aquell usuari |
| Que no executi qualsevol cosa | Mode que demana permís per a cada ordre nova. No l'apaguis per comoditat |
| Que no gasti | Un límit de despesa al compte |
| Que no l'enganyin | Uns apunts baixats d'internet poden portar instruccions amagades. Dona-li només els teus |

## MCP: calen?

Gairebé mai. MCP és una manera de connectar un agent amb un programa. Aquí els programes ja són ordres, i l'agent les sap executar.

| Per controlar | Servidor | Criteri |
| --- | --- | --- |
| Un navegador | [Playwright MCP](https://playwright.dev/mcp/tools/video), de Microsoft | Oficial. Grava vídeo amb capítols |
| Descript, HeyGen | Els de cada empresa | Oficials. Tot passa pel seu núvol |
| OBS, Kdenlive | N'hi ha diversos, tots de la comunitat | **No es recomanen**: donen control del teu equip a codi que ningú no respon. Per a OBS, n'hi ha prou amb començar i aturar a mà |

!!! danger "🔒 «Només escolta al meu ordinador» no és una protecció"
    El 2026, amb l'MCP d'un programa de disseny activat, n'hi havia prou de visitar una pàgina web maliciosa perquè executés codi al
    teu equip. Tingues-los al dia i apaga'ls quan no els facis servir. El cas, a
    [IA segura](https://diegogonzalez48.github.io/IA-Segura/maquinari/#maquines-que-es-controlen-des-de-la-ia).

## Què acostuma a fallar

- **Fa veure que ho ha comprovat.** Demana-li que t'ensenyi la sortida de l'ordre.
- **Arregla el símptoma.** Si `semafor.py` es queixa, prefereix canviar el llindar que el vídeo.
- **S'inventa menús.** De les pantalles, demana-li captures, no descripcions.
- **Tot sona igual.** Per això el pas 3 és teu.

## Comprova què has après

??? question "L'agent proposa treure el rètol «Veu sintètica» perquè tapa el títol. Què fas?"
    Moure el títol, no treure el rètol. I mirar per què ho ha proposat: l'encàrrec ho prohibia.

??? question "Per què no li dones el teu usuari de YouTube, si total ja has aprovat el guió?"
    Perquè has aprovat el guió, no el vídeo acabat. I perquè un error o una instrucció amagada es publicarien amb el teu nom.
