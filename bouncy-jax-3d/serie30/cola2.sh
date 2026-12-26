# espera al chicle y va generando los capitulos que se agregan a lista.txt (termina con "fin")
cd /tmp/claude-0/s/808939570304/scratchpad/semana; while pgrep -f "[m]otor.py chicle [01] 2" >/dev/null; do sleep 10; done
n=1; while true; do c=$(sed -n ${n}p lista.txt); [ -z "$c" ] && { sleep 15; continue; }; [ "$c" = fin ] && break; case $c in s*[0-9]) cd ../serie;; *) cd ../semana;; esac; bash ../semana/cola.sh $c; cd ../semana; n=$((n+1)); done
