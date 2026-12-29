# Demos segures

**🌐 Web: <https://diegogonzalez48.github.io/Demos-Segures/>**

Demostrar que una cosa funciona en 90 segons, sense ensenyar cap contrasenya: gravar, muntar, subtitular i defensar. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0379 i la resta de mòduls tècnics). Unes 10 hores. Inclou una secció per a docents que volen fer vídeos amb IA.

| Carpeta | Què hi ha |
| --- | --- |
| `exemples/servei` | Un web de joguina i la demo de VHS que el grava |
| `exemples/revisa` | `revisa.py` busca fuites en textos i vídeos; `semafor.py` comprova un vídeo abans de lliurar-lo |
| `exemples/lab1` | La gravació amb onze fuites inventades, i com es fa |
| `exemples/munta` | Retallar, tapar, unir i exportar amb FFmpeg |
| `exemples/defensa` | Plantilla de Marp per a la defensa del projecte |
| `exemples/docent` | Dels apunts al vídeo narrat, demo de panells i encàrrec per a un agent |
| `exemples/dibuixos` | Genera els esquemes del web |

## Proves

```bash
python3 proves/prova.py        # el curs
python3 proves/prova.py ia     # la secció docent
```

A GitHub, amb Ubuntu 26.04, quan canvien els exemples i l'1 de cada mes.

**No provat:** OBS Studio, Shotcut, Windows, cap servei al núvol, la secció de l'agent i els laboratoris amb alumnat.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
