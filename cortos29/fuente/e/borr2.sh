# borr2.sh carpeta tomas...: vuelve a sacar esas tomas y enlaza las demás del borrador anterior
O=$1; shift; mkdir -p $O; for i in $(seq -f 'B%02g' 1 45); do case " $* " in *" $i "*) ;; *) ln -s $(realpath ../out/bor/$i) $O/$i;; esac; done
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "../v/bin/python tomas_g.py {} $O/{} --res 216,384,4 --parte 0/2 > $O/{}.log 2>&1"; echo FIN > $O/fin
