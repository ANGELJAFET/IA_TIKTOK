# hoja.sh ancho muestras instantes tomas... -> ../out/hoja_g.jpg (4 a la vez); cada corrida en carpeta nueva
W=$1; N=$2; T=$3; shift 3; O=../out/bg_$(date +%H%M%S); mkdir -p $O; H=$((W*16/9))
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "timeout 900 ../v/bin/python tomas_g.py {} $O/{} --res $W,$H,$N --en $T 2>&1 | grep -vE 'CUADRO|LISTO|Fra:|Saved|^\$|Blender quit|CUEW|Deprec|^ ' | tail -6 | cut -c1-300"
../v/bin/python hoja.py $O "$@"
