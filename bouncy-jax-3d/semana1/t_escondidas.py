E[1]=0; t=_p("b0",2.0)+.3; E["tapa"]=t; t=_p("c0",t+.35)+.1; E["corre"]=E["tapa"]+.45; t=max(t,E["corre"]+1.7)
E[2]=t; t=_p("b1",t+.4)+.35; t=_p("c1",t)+.2; E["pasa"]=t; t=_p("c2",t+2.2)+.4; t=_p("c3",t)+.1; E["sale"]=T["c3"]+.1; t=_p("b2",t+.1)+.35
E[3]=t; t=_p("b3",t+.2)+.2; t=_p("c4",t)+.2; E["tapb"]=t; E["trepa"]=t+.7; t=_p("b4",t+2.6)+.4
E[4]=t; t=_p("b5",t+.5)+.3; t=_p("b6",t+.35)+.25; E["arbol"]=t; t=_p("b7",t+1.1)+.3; t=_p("b8",t+.35)+.2; t=_p("c5",t)+.3
E[5]=t; t=_p("c6",t+.6)+.25; t=_p("b9",t)+.3; E["risa"]=t; E["fin"]=t+1.2; DUR=t+4.0
CORTES=[E[2],E[3],E[4],E[5]]; TIT=(("LAS",130,330,"white"),("ESCONDIDAS",165,500,"#8CF08A"))
