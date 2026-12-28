for q in $@; do (../v/bin/python escenas_c.py $q x 100 0 2>&1 | grep -E "CHOCA|DENTRO|Error" | cut -c1-230 | sed "s/^/$q /")& done; wait
