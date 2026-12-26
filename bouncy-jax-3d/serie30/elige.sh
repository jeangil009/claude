# musica y sonido de varios capitulos, uno tras otro
for c in "$@"; do ../pv/bin/python musica.py $c 2>&1 | tail -1; ../pv/bin/python audio.py $c 2>&1 | tail -1; done
