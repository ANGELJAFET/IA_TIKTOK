# borrador en movimiento: 1 de cada 2 cuadros
O=../out/bor; mkdir -p $O
printf 'B%02d\n' $(seq 1 45) | xargs -P 4 -I{} sh -c "../v/bin/python tomas_g.py {} $O/{} --res 216,384,4 --parte 0/2 > $O/{}.log 2>&1"
echo FIN > $O/fin
