E[1]=0; t=_p("b0",1.9)+.3; E["pas"]=t; t=_p("c0",t+.5)+.15; t=_p("b1",t)+.1; t=_p("b2",t)+.35
E[2]=t; E["p1"]=t; t=_p("b3",t+1.0)+.1; t=max(_p("c1",t)+.5,E["p1"]+3.4); E["p2"]=t; E["mon"]=t+1.0; t=_p("c2",E["mon"]+.15)+.25; t=_p("c3",t)+.15; E["caec"]=t; t+=.9
E[3]=t; E["p3"]=t; t=_p("b4",t+.4)+.1; E["arb"]=max(t,E["p3"]+1.5); t=E["arb"]+.4; t=_p("b5",t)+.1; E["pie"]=t; t=_p("b6",t+.6)+.4
E[4]=t; t=_p("b7",t+.3)+.1; t=_p("c4",t)+.1; E["lan"]=t; E["spl"]=t+1.0; t+=2.2; t=_p("b8",t)+.3; E["preg"]=t; t=_p("b9",t+.1)+.3; E["fin"]=t+1.0; DUR=t+4.0
CORTES=[E[2],E["p2"],E[3],E[4]]; TIT=(("EL HUEVO MISTERIOSO",92,330,"#FFD23F"),("5. ¡SE ESCAPÓ EL HUEVO!",72,470,"white"))
