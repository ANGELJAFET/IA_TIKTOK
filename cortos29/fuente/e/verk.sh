# verk.sh "tomas" "momentos" ancho,alto,muestras columnas -> carpeta nueva en ../out/v y ../out/hoja.jpg
O=../out/v/$(date +%H%M%S); mkdir -p "$O"; printf '%s\n' $1 | xargs -P 4 -I{} sh -c "timeout 500 ../v/bin/python tomas_k.py {} $O/{} --en ${2:-.5} --res ${3:-480,270,6} > $O/{}.log 2>&1; grep -hE 'Error|tomas_k|motor_k' $O/{}.log | grep -v CUEW | tail -3"
../v/bin/python hojak.py "$O" "$1" ${4:-3}
