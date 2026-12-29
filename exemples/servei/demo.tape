# La demo de la L2: abans, canvi, després i una prova que ha de fallar.
# cd exemples/servei && vhs demo.tape
Output demo.mp4
Output demo.gif
Require curl
Require python3

Set Shell bash
Set FontSize 36
Set Width 1280
Set Height 720
Set Padding 30
Set Theme "Catppuccin Mocha"
Set TypingSpeed 45ms

# Preparació: no surt al vídeo. Compte: el que hi ha aquí SÍ que surt al fitxer .tape.
Hide
Type "export PS1='$ ' PORT=8090; python3 web.py obert & disown; sleep 1; clear"
Enter
Sleep 2s
Show

Type "# 1. ABANS: qualsevol pot entrar a l'administracio"
Enter
Type "curl -s localhost:8090/admin"
Enter
Wait+Screen /Tauler/
Sleep 2s

Type "# 2. CANVI: ara demana una clau"
Sleep 2s
Enter
Hide
Type "pkill -f 'web.py obert'; (python3 web.py tancat & disown) 2>/dev/null; sleep 1; clear"
Enter
Sleep 2s
Show
Type "# 3. DESPRES: la mateixa ordre"
Enter
Type "curl -s localhost:8090/admin"
Enter
Wait+Screen /Prohibit/
Sleep 2s

Type "# 4. I la resta continua funcionant"
Enter
Type "curl -s localhost:8090/"
Enter
Wait+Screen /Benvingut/
Sleep 3s

Hide
Type "pkill -f 'web.py tancat'"
Enter
