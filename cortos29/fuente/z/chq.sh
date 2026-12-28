echo $1 | tr ' ' '\n' | xargs -P 4 -I{} sh -c "NI=${2:-5} timeout 600 ../v/bin/python choques_z.py {} > ch/{}.txt 2>&1"
for i in $1; do echo "== $i"; grep -v -E 'CUEW|^$' ch/$i.txt | cut -c1-700 | tail -4; done
