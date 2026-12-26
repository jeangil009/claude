def tocs(t,m=2,g=1.0):
    for i in range(m): pon(t+i*.15*2,rui(.12,250,1400,38),1.1*g); pon(t+i*.15*2,bar(320,210,.10),.40*g)
def rueda_(a,b,pan=0): x=np.arange(int((b-a)*SR))/SR; pon(a,rui(b-a,60,500,.0,3)*(.65+.35*np.sin(2*np.pi*4*x))*np.minimum(1,(b-a-x)*4),.55,pan)
def chapuzon(t): pon(t,rui(1.1,250,5000,3.2),1.1); pon(t,bar(300,70,.35),.5); [pon(t+.5+i*.13,rui(.08,1500,6000,40),.25,(-1)**i*.4) for i in range(7)]; [pon(t+1.0+i*.32,glu(300+40*(i%3)),.30,.2) for i in range(7)]
FX.update(
s01="""patin(.3,1.9); pon(E["tro"],rui(.3,80,900,14),.9); tocs(E["tro"]+.02,1,.8); pasos(E["corre"],E["corre"]+2.0,.21,.3); pon(E["flo"]-.1,rui(.7,1200,6000,4,6),.4); bril(E["flo"]+.4); salto_(E["pat"],.2); tocs(E["pum"],1,1.1); cae(E["pum"]+.35); pon(E["mue"],bar(220,300,.18),.16); pon(E["mue"]+.2,bar(300,220,.18),.14); salto_(E["mue"]+.1)
for k in np.arange(E["mu2"],E["mu2"]+1.0,.17): tocs(k,1,.5)
for k in(E["mu3"],E["mu3"]+1.2): pon(k,boing(.4,200),.16)
bril(E["mu3"]+.1)""",
s02="""patin(.3,1.8); pon(1.8,rui(3.6,2500,6000,.0,2)*(np.sin(2*np.pi*13*np.arange(int(3.6*SR))/SR)>0),.05); salto_(E["gorro"],.2); pon(E["gorro"]+.55,bar(500,380,.2),.12)
for k in np.arange(E["gorro"]+.7,E["vuela"]-.1,.13): pon(k,bar(240,300,.09),.07)
plop(E["vuela"],1.3); pon(E["vuela"]+.05,bar(500,1900,.8),.12); pasos(E["buf"],E["buf"]+2.0,.18,.1); pon(E["buf"],rui(2.0,700,3000,.2,4),.10); pon(E["buf"]+2.0,boing(.5,220),.3,.2); bril(E["abz"]+.8); pon(E["abz"]+.5,bar(260,340,.6),.06); bril(E["ya"]); tocs(E["toc"]); tocs(E["toc2"]); tocs(E["toc3"])""",
s03="""patin(.3,1.8); tocs(T["b2"]+.1,2,.4); tocs(E["r1"]); tocs(T["c2"]+.1,2,.35); tocs(E["r2"]); tocs(T["b5"]+.1,3,.4); tocs(E["r3"],3); plop(T["c3"]-.15,.5)
for k in np.arange(E["mus"],E["alto"]-.05,.5): bote(k,.8,.3); bote(k+.25,.45,.3)
bril(E["luz"]); bril(E["luz"]+.9); pon(E["luz"],bar(300,900,1.2),.07)""",
s04="""grillo(.6,DUR-2); patin(.3,1.8); pon(E["azul"],bar(700,300,.7),.09); patin(E["bai"],E["ama"]-.1); pon(E["ama"],bar(300,900,.5),.10); bril(E["ama"])
for k in np.arange(E["cos"],E["rojo"]-.1,.12): pon(k,bar(600+r.uniform(-80,80),760,.08),.06)
pon(E["rojo"],rui(1.0,900,7000,1.2,8),.40); pon(E["rojo"],bar(200,900,.5,.04),.14); cae(E["rojo"]+.45); pon(E["cal"],bar(700,350,.6),.06); bril(E["cal"]+.2)
for k in(E["dor"]+.6,): pon(k,rui(1.0,150,700,1.2,3)*(1+.6*np.sin(2*np.pi*24*np.arange(int(1.0*SR))/SR)),.14,-.2)
tocs(E["mue"]+.1,2,.4); rueda_(E["mue"]+1.0,E["ido"]+.4,.4); salto_(E["des"],-.1); pon(E["des"]+.05,boing(.4,260),.2)""",
s05="""patin(.3,1.7); rueda_(E["pas"]+.2,E["pas"]+4.4,0); patin(E[2]-.4,E[2]); rueda_(E["p1"],E["p2"]-.2); patin(E["p1"]+.6,E["p1"]+2.6); pasos(E["p1"]+1.0,E["p2"]-.2,.2); rueda_(E["p2"],E["mon"]); salto_(E["mon"]-.3,-.2,.16); pasos(E["mon"]+.2,E["caec"],.10); cae(E["caec"]+.4); rueda_(E["caec"],E[3]); rueda_(E["p3"],E["arb"]); tocs(E["arb"],1,1.5); pon(E["arb"],boing(.5,150),.34,.3); pon(E["arb"]+.1,rui(1.2,1200,6000,2.5,6),.35,.4); bote(E["arb"]+.8,.8); salto_(E["pie"]); rueda_(E["pie"],E["pie"]+1.4,-.4); rueda_(E[4],E["lan"]); pon(E["lan"],bar(300,1100,.9),.12,.2); chapuzon(E["spl"])""",
s06="""patin(.3,1.8); [pon(E["sale"]-.8+i*.13,glu(320+50*i),.30,.4) for i in range(6)]; pon(E["sale"],rui(.9,250,5000,4),.9,.4); pon(E["sale"],bar(200,700,.3),.12,.4); pon(E["nub"]+.2,bar(700,1100,.5),.08,.5)
for a,l in((E["so1"],1.0),(E["so2"],E["lle"]-E["so2"])): pon(a-.4,rui(.4,1500,6000,.0,5),.10,.5); pon(a,rui(l,400,3000,.2,6),.55,.3)
bril(E[3]+.4); [pon(E[3]+.3+i*.3,glu(500+40*(i%3)),.14) for i in range(6)]; pon(T["b10"]-.1,rui(.5,40,300,7),.8)""",
s07="""patin(.3,1.6); plop(E["gor"]+.1,.7); bril(E["gor"]+.2); pon(E["den"],bar(350,850,.25),.13); cae(E["den"]+.6); pasos(E[3],E["h1"],.2); patin(E["h2"]-.3,E["h2"]+.7); patin(E["h3"]-.7,E["h3"]+.1); pasos(E["h2"]-.3,E["h2"]+.7,.18); pasos(E["h3"]-.7,E["h3"]+.1,.18)
for i in range(6): pon(E["som"]+.2+i*.62,rui(.55,60,900,3,8),.95,.6-.24*i)
pon(E["som"]+.4,rui(3.2,150,1200,.3,1),.22); bril(E["som"]+1.6)""",
s08="""grillo(.5,DUR-2); patin(.3,1.6)
for a,b,p in((E["d1"]+.6,E["cae"],-.2),(E["d2"]+.6,T["b5"]-.2,.2),(E["d3"]+.8,E["cr1"],-.2)):
    for k in np.arange(a,max(a+.1,b-.6),1.5): pon(k,rui(.9,150,700,1.2,3)*(1+.6*np.sin(2*np.pi*24*np.arange(int(.9*SR))/SR)),.17,p)
pon(E["cae"],bar(500,200,.3),.12,-.2); tocs(E["cae"]+.25,1,.6); salto_(E["cae"]+.6,-.2)
for k in("cr1","cr2","cr3"): crac(E[k])
salto_(E["cr2"]+.25)""",
s09="""patin(.3,1.6)
for a,l in((E["r1"],.9),(E["j1"]+.1,E["j1b"]-E["j1"]+.5),(E["j2"],1.0),(E["j3"],1.0)):
    for i,k in enumerate(np.arange(a,a+l,.15)): pon(k,bar(520+90*(i%2)-10*i,700+60*(i%2)-10*i,.10),.13,.05)
for k in(E["r1"]+.7,E["j1b"]+.25,E["j2"]+.9,E["j3"]+.9): crac(k)
for i in range(3): pon(E["car"]+.05+i*.45,boing(.35,200+70*i),.26,-.2)
for i in range(6): pon(E["ore"]+i*.23,bar(400+150*(i%2),650+150*(i%2),.12),.09,.3)
crac(E["pat"]-.45); crac(E["pat"]-.2); plop(E["pat"],1.1); bril(E["pat"]+.1)""",
s10="""patin(.3,1.6); [tocs(k,1,.35) for k in np.arange(T["b1"],E[2],.28)]
for k in np.arange(E["cr"],E["pum"]-.1,.22): crac(k,.7)
plop(E["pum"],1.5); crac(E["pum"],1.3); pon(E["pum"]+.05,bar(400,1700,.9),.13,.3); bril(E["pum"]+.1); bril(E["pum"]+.8); pon(E["ach"]+.05,rui(max(.2,E["bur"]-E["ach"]-.1),1500,5000,.0,2),.09); pon(E["bur"],rui(.35,700,7000,9),.7)
for i in range(12): pon(E["bur"]+.15+i*.11,glu(500+90*((i*5)%7)),.16,(-1)**i*.4)
for i in range(6): plop(E["bur"]+3.0+i*.12,.18)
salto_(T["b8"]+.6,.1,.10); pasos(E["abz"],E["abz"]+.6,.14); bril(T["d3"]); pon(T["b9"]-.05,boing(.45,240),.2,-.2)""")
def crac(t,g=1.0): pon(t,rui(.05,1200,8000,60),1.0*g); pon(t+.05,rui(.04,2000,9000,70),.7*g); pon(t+.12,rui(.07,1000,7000,45),.8*g)
