printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "timeout 600 ../v/bin/python choques_g.py {} 2>&1 | grep -E 'CHOQUE|Error' | grep -vE 'CUEW' | cut -c1-900"
