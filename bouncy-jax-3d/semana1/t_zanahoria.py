E[1]=0; t=_p("c0",1.7)+.3; E["entra"]=1.6; t=_p("b0",max(t,3.3))+.4; E["mira"]=t; E["muerde"]=t+1.0; E["ma"]=E["muerde"]+.55; E["traga"]=t+3.0; t+=3.1
E[2]=t; t=_p("b1",t+.2)+.2; t=_p("b2",t)+.35; t=_p("c1",t)+.5
E[3]=t; t=_p("b3",t+.55)+.35; t=_p("c2",t)+.5
E[4]=t; t=_p("b4",t+.7)+.3; E["sigue"]=t; t=_p("b5",t+.5)+.2; E["llega"]=max(t,E["sigue"]+3.0); t=E["llega"]+1.1; E["salta"]=t; t=_p("b6",t+.15)+.35
E[5]=t; t=_p("b7",t+.1)+.35; t=_p("c3",t)+.3; E["hip"]=t+.05; t+=.9; t=_p("b8",t)+.2; t=_p("c4",t)+.3; E["come"]=t; E["ultimo"]=t+2.6; E["fin"]=t+3.6; DUR=t+6.2
CORTES=[E[2],E[3],E[4],E[5]]; TIT=(("¿QUIÉN MORDIÓ",125,360,"white"),("LA ZANAHORIA?",135,530,"#FFA23C"))
