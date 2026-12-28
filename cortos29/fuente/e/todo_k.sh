# bash todo_k.sh [IDs]: brazos, trenzas y choques
IDS=${1:-$(python3 -c "import json; print(' '.join(a for a,b,c in json.load(open('tiempos.json'))['tomas']))")}
echo $IDS | tr ' ' '\n' | xargs -P 4 -n 1 timeout 900 ../v/bin/python calc_k.py > calc.log 2>&1; bash une_k.sh
echo $IDS | tr ' ' '\n' | xargs -P 4 -n 1 timeout 900 ../v/bin/python choques_k.py > ch.log 2>&1; echo listo > ch.fin
