# verk.sh "tomas" "momentos" ancho,alto,muestras columnas -> carpeta nueva en ../o3/v y ../out/hoja.jpg
O=../o3/v/$(date +%H%M%S); mkdir -p "$O"; printf '%s\n' $1 | xargs -P 4 -I{} sh -c "timeout 500 ../v/bin/python tomas_z.py {} $O/{} --en ${2:-.5} --res ${3:-270,480,6} > $O/{}.log 2>&1; grep -hE 'Error|tomas_z|motor_z' $O/{}.log | grep -v CUEW | tail -3"
../v/bin/python hojak.py "$O" "$1" ${4:-3}
