#!/bin/sh
# BoProfit Pocket for the terminal. MIT licence. https://boprofit.com/pocket
# Usage: boprofit-pocket            asks the questions
#        boprofit-pocket BUY EXTRA SELL SOLD DAILY
#        boprofit-pocket --app      opens the full version in the browser
APP=/usr/share/boprofit-pocket/index.html
case "$1" in
  --app) [ -f "$APP" ] || APP="https://boprofit.com/pocket"
    for o in xdg-open open termux-open; do command -v $o >/dev/null 2>&1 && exec $o "$APP"; done; echo "Open this in a browser: $APP"; exit 0 ;;
  -h|--help) sed -n '2,6p' "$0" | cut -c3-; exit 0 ;;
esac
if [ $# -eq 0 ]; then
  printf 'I pay for one: '; read -r a; printf 'Bag, transport and other cost for one: '; read -r b
  printf 'I sell one for: '; read -r c; printf 'Sold today: '; read -r d; printf 'Rent, wages and power for one day: '; read -r e
  set -- "$a" "$b" "$c" "$d" "$e"
fi
LC_ALL=C awk -v a="${1:-0}" -v b="${2:-0}" -v s="${3:-0}" -v q="${4:-0}" -v y="${5:-0}" 'BEGIN{
  a+=0;b+=0;s+=0;q+=0;y+=0; if(s<=0){print "Type a selling price above zero, for example: boprofit-pocket 250 20 450 18 1500";exit 1}
  o=s-a-b; t=o*q-y; if(t==0)t=0; printf "You keep on one: %.2f\nMargin: %.1f%%\nProfit today: %.2f\n",o,o/s*100,t
  if(o<=0)print "You lose money on every one you sell."
  else{ if(y>0){n=y/o;m=int(n);if(m<n-1e-9)m++;printf "Sell at least %d a day to cover your daily costs.\n",m}
  printf "With a 10%% discount you keep %.2f on one.\n",s*.9-a-b}}'
