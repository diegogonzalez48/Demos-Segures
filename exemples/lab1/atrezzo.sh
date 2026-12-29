# shellcheck shell=bash
# Decorat del lab 1: ordres falses que escriuen dades inventades. No toca res de l'equip.
export PS1='$ '
whoami() { echo marta; }
mysql() { printf 'count(*)\n1482\n'; }
curl() { echo 203.0.113.45; }
history() { printf '  211  cd /srv/botiga\n  212  sshpass -p Tardor2026 ssh admin@10.10.10.21\n  213  history\n'; }
cat() {
  case $1 in
    .env) printf 'BD_HOST=10.10.10.31\nAPI_KEY=demo_9f2b7c41aa\nMODE=produccio\n' ;;
    *) printf 'Botiga d empresa.lab\nDubtes: marta.soler@example.com\n' ;;
  esac
}
head() { printf -- '-----BEGIN OPENSSH PRIVATE KEY-----\nAQUESTA-CLAU-ES-DE-MENTIDA-I-NO-OBRE-RES\n'; }
