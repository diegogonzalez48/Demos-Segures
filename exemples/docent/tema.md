---
marp: true
paginate: true
style: |
  section { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 34px; background: #fff; color: #17313a; }
  h1 { color: #00695c; }
  code { background: #e0f2f0; }
---

# Què és una VLAN?

Un commutador, diverses xarxes

<!--
Imagina una oficina amb un sol commutador. Hi ha els ordinadors dels treballadors, els servidors i la Wi-Fi dels convidats.
-->

---

# El problema

- Tothom és a la mateixa xarxa
- Un convidat pot arribar als servidors

<!--
Si tot va al mateix lloc, un convidat pot intentar entrar als servidors. No volem comprar tres commutadors.
-->

---

# La solució

Cada port, a la seva VLAN: `10`, `20`, `40`

<!--
Amb les VLAN, un commutador es comporta com si fossin tres. Per passar de l'una a l'altra cal un encaminador, i allà decideixes qui passa.
-->
