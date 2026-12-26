cd ../v3; e/bin/python gen10.py 23 s21_B,s21_C,s23_C,s24_B,s24_C,s25_B,s25_D,s26_B,s26_C,s27_D,s28_C,s30_D,s30_M 2>&1 | grep " s en "; cd ../serie
for c in 21 22 23 24 25 26 27 28 29 30; do ../pv/bin/python corta_f.py s$c > corta_s$c.log 2>&1; grep -E "ELEGIDA|Error" corta_s$c.log | sed "s/^/s$c /"; done
