E[1]=0; t=_p("b0",1.9)+.1; E["luz"]=t; t=_p("b1",t+.6)+.1; t=_p("c0",t)+.2; t=_p("b2",t)+.15; t=_p("o0",t)+.3; E["z1"]=t; t=_p("b3",t+.8)+.35
E[2]=t; t=_p("b4",t+.1)+.1; E["w2"]=t; t=_p("o1",t+.3)+.15; t=_p("b5",t)+.2; E["z2"]=t; t=_p("b6",t+.8)+.1; t=_p("d0",t)+.05; E["cos"]=t; t=_p("d1",t)+.6
E[3]=t; t=_p("b7",t+.1)+.1; t=_p("c1",t)+.1; t=_p("b8",t)+.05; E["bum"]=t; t+=1.5; E["w3"]=t; t=_p("o2",t+.4)+.1; t=_p("b9",t)+.35
E[4]=t; t=_p("b10",t+.1)+.2; t=_p("o3",t)+.1; t=_p("o4",t)+.2; t=_p("o5",t)-.2; E["z3"]=t; t=_p("c2",t+.8)+.05; t=_p("b11",t)+.3; E["preg"]=t; t=_p("b12",t+.1)+.1; t=_p("b13",t)+.3; E["fin"]=t; DUR=t+3.0
GOLP=[E["bum"]+.25*i for i in range(6)]
CORTES=[E[2],E[3],E[4]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("23. EL OSO DORMILÓN",84,470,"white"))
