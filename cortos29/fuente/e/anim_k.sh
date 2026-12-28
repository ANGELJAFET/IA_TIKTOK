# borrador en movimiento: bash anim_k.sh carpeta W,H,MUESTRAS PASO "IDS"
O=$1; IDS=${4:-$(python3 -c "import json; print(' '.join(a for a,b,c in json.load(open('tiempos.json'))['tomas']))")}
echo $IDS | tr ' ' '\n' | xargs -P 4 -I{} sh -c "timeout 900 ../v/bin/python tomas_k.py {} $O/{} --res $2 --cada $3 --jpg > $O/{}.log 2>&1"
