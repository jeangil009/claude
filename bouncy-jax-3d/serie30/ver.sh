# ver.sh capitulo t1,t2,...  (un solo proceso)
C=$1; D=t_v_$C; mkdir -p $D; touch -d '1 second ago' $D/.ini; TD=$D timeout 175 ../bv/bin/python motor.py $C t $2 2>&1 | grep -E "Error|line [0-9]"; montage -label '%t' $(find $D -name "*.png" -newer $D/.ini | sort) -tile 4x -geometry 480x270+3+3 PNG24:v_$C.png
