E[1]=0; t=_p("b0",1.9)+.3; E["sale"]=t; t=_p("b1",t+.5)+.1; t=_p("b2",t)+.35
E[2]=t; t=_p("b3",t+.6)+.1; t=_p("b4",t)+.2; E["p1"]=t+.35; t=_p("b5",t+.8)+.1; E["p2"]=t+.5; t=_p("c0",t)+.1; t=max(t,E["p2"]+.6); t=_p("c1",t)+.1; E["p3"]=t+.35; t=_p("d1",t)+.4; t=_p("b6",t)+.35
E[3]=t; t=_p("b7",t+.1)+.2; E["m1"]=t; t+=2.2; E["mal"]=t; t=_p("c2",t+.4)+.0; t=_p("b8",t)+.1; t=_p("b9",t)+.2; E["m2"]=t; t+=2.8; t=_p("d0",t)+.1; t=_p("b10",t)+.4
E[4]=t; t=_p("b11",t+.4)+.3; E["preg"]=t; t=_p("b12",t+.1)+.1; t=_p("b13",t)+.3; E["fin"]=t; DUR=t+3.0
NOT1=[(E["m1"]+.45*i,k) for i,k in enumerate((0,2,4,2))]+[(E["mal"],5)]; NOT2=[(E["m2"]+.45*i,k) for i,k in enumerate((0,2,4,2,4,3))]
PIS=[(E["p1"],0),(E["p1"]+.35,1),(E["p2"],4),(E["p3"],2)]+NOT1+NOT2
CORTES=[E[2],E[3],E[4]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("19. EL PUENTE QUE CANTA",72,470,"white"))
