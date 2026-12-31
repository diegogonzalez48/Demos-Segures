# Demos segures

«Funciona, de debò, ahir anava.» Aquest curs serveix per no haver de dir mai més aquesta frase: aprendràs a **demostrar** que una cosa funciona, en 90 segons, sense ensenyar cap contrasenya pel camí. CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    No és un curs d'edició de vídeo. Ningú no et posarà nota per les transicions. És un curs de **proves**: què vull demostrar, com ho ensenyo i com sé que és veritat.

<video controls muted playsinline width="100%" src="assets/demo.mp4"></video>

*Una demo sencera, en vint segons. El guió que l'ha gravat té una cinquantena de línies i es pot tornar a executar: és a la [L2](l2-terminal.md).*

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Pensar | [L0 · Què vull demostrar?](l0-que.md) | Escriure un guió de 90 segons | 45 min |
| | [L1 · Pantalla neta](l1-pantalla.md) | No ensenyar el que no toca | 45 min |
| 2 · Gravar | [L2 · El terminal](l2-terminal.md) | Fer demos que es repeteixen soles | 75 min |
| | [L3 · L'escriptori](l3-escriptori.md) | Gravar finestres i màquines virtuals | 60 min |
| | [L4 · Retallar i subtitular](l4-muntatge.md) | Deixar-ho a punt de lliurar | 60 min |
| 3 · Explicar | [L5 · L'esquema de la meva xarxa](l5-esquema.md) | Fer un dibuix que s'entén | 45 min |
| | [L6 · Diapositives](l6-diapositives.md) | Escriure-les com a text | 45 min |
| | [L7 · La defensa](l7-defensa.md) | Assajar, i tenir un pla B | 45 min |
| 4 · Laboratoris | [Lab 1 · La gravació que ensenya massa](labs/lab1.md) | Trobar onze fuites | 60 min |
| | [Lab 2 · La demo del teu servei](labs/lab2.md) | Fer-ho tot, de cap a peus | 2 h |

Unes **10 hores**. Curs curt, de 4 hores: L0, L1, L2 i lab 1.

!!! tip "Ets docent i vols fer vídeos amb IA?"
    Tens una secció pròpia: [Vídeos amb IA, per a docents](docents/index.md). Inclou un exemple que passa dels teus apunts a un vídeo narrat en català sense enviar res a ningú.

## Què necessites

```bash
sudo apt install ffmpeg asciinema tesseract-ocr obs-studio mpv
git clone https://github.com/diegogonzalez48/Demos-Segures && cd Demos-Segures
```

VHS i Marp s'instal·len a la [L2](l2-terminal.md) i a la [L6](l6-diapositives.md). Tot és gratuït, i cap exercici no necessita un compte.

!!! warning "Aquest contingut caduca"
    Versions comprovades el **31/12/2026** amb Ubuntu 26.04. Cada pàgina porta la data de revisió a dalt i avisa en vermell quan ha caducat. Què ha canviat: [historial](canvis.md).

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Les persones, claus i adreces dels exemples són inventades.
