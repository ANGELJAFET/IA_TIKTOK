# calcs.sh "IDS": brazos y trenzas, en 4 partes -> brazos_e.json trenzas_e.json
IDS=${1:-$(python3 -c "import json; print(' '.join(a for a,b,c in json.load(open('tiempos.json'))['tomas']))")}
echo $IDS | tr ' ' '\n' | xargs -P 4 -I{} sh -c "timeout 900 ../v/bin/python calc_e.py {} 2>&1 | grep -E 'ERR|Error|^E' | cut -c1-400"
python3 - <<'P'
import json,glob,os
B,T={},{}
for f in sorted(glob.glob('calc/*.json')): i=os.path.basename(f)[:-5]; q=json.load(open(f)); B[i]=q['b']; T[i]=q['t']
json.dump(B,open('brazos_e.json','w')); json.dump(T,open('trenzas_e.json','w')); print(len(B),'tomas')
P
