# genera un capitulo completo: musica, audio e imagenes (2 procesos de 2 hilos)
for c in "$@"; do
  ../pv/bin/python musica.py $c && ../pv/bin/python audio.py $c || exit 1
  for i in 0 1; do ../bv/bin/python motor.py $c $i 2 > r_$c$i.log 2>&1 & done; wait
  echo "$c $(ls g_$c/0*.png | wc -l) $(grep -h Error r_$c?.log | head -2)"
done
