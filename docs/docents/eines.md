# 2 · Triar una eina

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comprova'l a la font oficial. <a href="https://github.com/diegogonzalez48/Demos-Segures/issues">Comunica un error</a>.</p>

!!! warning "Preus i condicions del 31/12/2026"
    Surten de la web de cada empresa, enllaçada a la taula, i canvien sovint. **Cap servei de pagament s'ha provat aquí.**

<figure markdown="span">
  ![Amb eines locals res no surt del teu equip; al núvol, la veu i la cara arriben a una empresa](../assets/on-va-la-veu.svg){ width="800" }
</figure>

## Primer, tres preguntes

1. **Hi surt algú que no soc jo?** Aleshores, res al núvol.
2. **El centre ho té autoritzat?** Demana la llista. Les Orientacions diuen que n'hi ha d'haver una (OIA-15).
3. **D'aquí a dos anys ho podré tornar a editar?** Si l'original només viu en un web de pagament, no.

## Local

| Eina | Què fa | Cost | Es controla per ordres | Comentari |
| --- | --- | --- | --- | --- |
| **`narra.py`** (d'aquest curs) | Diapositives a vídeo narrat | 0 € | Sí | La recomanada per començar |
| **Piper** | Veu en català | 0 € | Sí | Correcta i ràpida, una mica plana |
| **Matxa** (projecte AINA) | Veu en quatre variants del català | 0 € | Sí | La [versió 2](https://huggingface.co/BSC-LT/matxa-tts-v2-ca-multiaccent-graphemes) és del BSC. **Només per a ús no comercial**. Demana més feina d'instal·lar |
| **whisper.cpp** | Subtítols | 0 € | Sí | S'ha de corregir |
| **VHS, Playwright** | Demos amb guió | 0 € | Sí | Es tornen a gravar soles |
| **Remotion** | Animacions amb codi | 0 € per a tu com a persona | Sí | Si és per al **centre**, cal [demanar-los permís per escrit](https://www.remotion.dev/docs/license/faq) |

## Núvol

| Eina | Què fa | Cost | API o MCP | Compte amb |
| --- | --- | --- | --- | --- |
| **Google Vids i Gemini Notebook** (abans NotebookLM) | Muntar vídeos; resums en vídeo de les teves fonts | Consulta-ho a la consola del centre | — | A l'[XTEC](https://projectes.xtec.cat/ia/) consten «en procés» de validació, prevista per al gener de 2027. Els resums en vídeo **s'equivoquen**: mira'ls sencers |
| **[Descript](https://www.descript.com/tools/text-to-speech)** | Editar el vídeo editant-ne el text | Des de 24 $/mes, o 16 pagant l'any. Pla gratuït amb marca d'aigua | [API](https://help.descript.com/api-and-mcp/api) i [MCP](https://www.descript.com/mcp) oficials | Amb l'MCP, per baixar el vídeo l'has de publicar abans en un enllaç |
| **[HeyGen](https://www.heygen.com/pricing)** | Un avatar que parla | Gratuït: 3 vídeos d'un minut al mes, amb marca d'aigua. De pagament, des de 29 $/mes | API i MCP oficials | La teva cara i la teva veu queden en un servidor aliè |
| **[Synthesia](https://www.synthesia.io/pricing)** | El mateix, pensat per a empreses | Gratuït: [10 minuts al mes](https://help.synthesia.io/en/articles/9994493-what-is-synthesia) | API | El mateix |
| **[ElevenLabs](https://elevenlabs.io/pricing)** | Veu molt natural | Gratuït limitat; clonar la veu, des de 6 $/mes | API | Exigeix permís de qui té la veu. Comprova com sona el català |

### Què fan amb el que hi puges?

| Servei | Hi entrena? | On són les dades? | Edat mínima |
| --- | --- | --- | --- |
| **Gemini Notebook**, amb compte de centre | [No](https://support.google.com/gemininotebook/answer/16164461) | No ho hem trobat | Totes, amb compte de centre |
| **Synthesia** | [No](https://www.synthesia.io/ai-governance), si no li ho demanes | [Unió Europea](https://www.synthesia.io/legal/security-practices) (Irlanda) | [18 anys](https://www.synthesia.io/legal/user-terms-of-service), amb excepcions |
| **Descript** | [Només si ho acceptes](https://help.descript.com/account-and-app-settings/data-privacy) | [Estats Units](https://www.descript.com/privacy) i altres països | [13 anys](https://www.descript.com/terms), amb els pares fins als 18 |
| **ElevenLabs** | [Sí, si no ho desactives](https://elevenlabs.io/terms-of-use-eu) al compte | [Estats Units](https://elevenlabs.io/docs/product-guides/administration/data-residency). A la Unió Europea, només amb el pla d'empresa | 18 anys |
| ⚠ **HeyGen** | [Sí](https://www.heygen.com/privacy). Per evitar-ho, [cal escriure un correu](https://www.heygen.com/enterprise/compliance) | [Estats Units](https://www.heygen.com/security) | [18 anys](https://www.heygen.com/terms) |

El **⚠** vol dir que hi pot entrenar i que no hem trobat cap botó per evitar-ho. No hem trobat les condicions de Google Vids per separat. Per a models de vídeo, música i imatge, mira
la [comparativa d'IA segura](https://diegogonzalez48.github.io/IA-Segura/multimedia/#que-fan-amb-el-que-hi-puges).

## La meva recomanació

- **Per començar:** `narra.py` amb la teva veu. Zero euros, zero permisos i es pot tornar a fer.
- **Si no vols gravar-te:** el mateix, amb Piper.
- **Si el centre valida Google Vids:** bona opció per a qui no vol tocar el terminal.
- **Si en fas molts i pagues tu:** Descript és la que millor es deixa controlar per una IA. Amb material teu i sense alumnes.
- **Avatars:** no els recomano. Costen, demanen la teva cara i no expliquen millor una VLAN.

## Si contractes res

- [ ] Compte del centre o teu, però **mai** amb dades d'alumnes
- [ ] Desactiva que entrenin amb el teu contingut. Si no hi ha botó, escriu-los **abans** de pujar res
- [ ] Baixa't l'original i el vídeo, i guarda'ls fora
- [ ] Apunta quan es renova. I apunta com es dona de baixa
