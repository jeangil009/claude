E[1]=0; t=_p("b0",1.9)+.2; t=_p("b1",t)+.15; t=_p("c0",t)+.2; E["va"]=t; t+=1.0
E[2]=t; t=_p("b2",t+.5)+.1; t=_p("b3",t)+.15; t=_p("d0",t)+.0; E["bur"]=t; t=_p("b4",t+.8)+.2; E["cof"]=t; t=_p("b5",t+.2)+.3
E[3]=t; t=_p("b6",t+.2)+.1; t=_p("c1",t)+.15; E["ab"]=t; t+=.9; t=_p("b7",t)+.4
E[4]=t; t=_p("b8",t+.3)+.1; t=_p("c2",t)+.1; t=_p("d1",t)+.1; t=_p("b9",t)+.1; t=_p("b10",t)+.35; E["no"]=t; t=_p("b11",t)+.1; t=_p("b12",t)+.1; t=_p("c3",t)+.4
E[5]=t; E["preg"]=t; t=_p("b13",t+.2)+.1; t=_p("b14",t)+.3; E["fin"]=t; DUR=t+3.0
CORTES=[E[2],E[3],E[4],E[5]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("14. LA PUERTA DEL ÁRBOL",76,470,"white"))
