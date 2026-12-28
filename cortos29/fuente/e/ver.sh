# ver.sh ancho muestras tomas... -> hoja
W=$1; N=$2; shift 2; for i in $@; do (../v/bin/python muestras3.py $i ../out/p$i.png $W $N 2>&1 | grep -E "LISTO|Error:|gallo.py|muestras3.py" | tail -4) & [ $(jobs -r | wc -l) -ge 2 ] && wait -n; done; wait
../v/bin/python -c "
import sys;from PIL import Image as I
a=[I.open(f'../out/p{i}.png').convert('RGB') for i in sys.argv[1:]];w,h=a[0].size;s=I.new('RGB',(w*len(a),h))
[s.paste(x,(w*i,0)) for i,x in enumerate(a)];s.save('../out/hoja.jpg',quality=90)" $@
