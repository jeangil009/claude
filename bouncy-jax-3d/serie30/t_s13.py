E[1]=0; t=_p("b0",1.9)+.2; t=_p("b1",t)+.1; t=_p("c0",t)+.1; t=_p("d0",t)+.4
E[2]=t; t=_p("b2",t+.3)+.1; t=_p("b3",t)+.15; E["em"]=t; t=_p("b4",t)+.5; t=_p("c1",t)+.1; t=_p("b5",t)+.4
E[3]=t; t=_p("b6",t+.1)+.1; t=_p("b7",t)+.1; t=_p("c2",t)+.1; E["cos"]=t+.4; t=_p("b8",t+.5)+.6; t=_p("b9",t)-.1; E["ach"]=t; t=_p("d1",t); E["bur"]=t-.45; t+=1.1; E["chi"]=E["bur"]+.05
E[4]=t; t=_p("d2",t+.2)+.1; t=_p("b10",t)+.4; E["ab"]=t; t=_p("b11",t+.3)+.1; t=_p("b12",t+.3)+.1; t=_p("c3",t)+.3; E["preg"]=t; t=_p("b13",t+.1)+.1; t=_p("b14",t)+.3; E["fin"]=t; DUR=t+3.0
CORTES=[E[2],E[3],E[4]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("13. ¡QUÉ GRANDE ESTÁS!",80,470,"white"))
