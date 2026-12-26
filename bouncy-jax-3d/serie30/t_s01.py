E[1]=0; t=_p("b0",2.3)+.35; E["corre"]=t; t=_p("c0",t)+.05; E["tro"]=max(t,E["corre"]+1.5); t=_p("b1",E["tro"]+.05)+.9
E[2]=t; t=_p("b2",t+.3)+.35; E["flo"]=t; t=_p("b3",t+1.1)+.15; t=_p("c1",t)+.3; t=_p("b4",t)+.4
E[3]=t; t=_p("c2",t+.2)+.15; E["pat"]=t+.1; E["pum"]=t+.55; t=_p("b5",E["pum"]+.75)+.5; E["mue"]=t; t=_p("b6",t+.75)+.2; t=_p("c3",t)+.4
E[4]=t; E["mu2"]=t+.5; t=_p("b7",t+1.6)+.2; t=_p("c4",t)+.4; t=_p("b8",t)+.4; E["preg"]=t; t=_p("b9",t+.2)+.3; E["mu3"]=t+.3; E["fin"]=t+1.2; DUR=t+4.2
CORTES=[E[2],E[3],E[4]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("1. EL SECRETO DEL JARDÍN",66,470,"white"))
