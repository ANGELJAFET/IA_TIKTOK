for i in 1 2 3 4 5; do ../v/bin/python muestras3.py $i ../out/f$i.png 810 20 2>&1 | grep -E "LISTO|Error"; done
