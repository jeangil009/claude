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
s05="""patin(.3,1.7); rueda_(E["pas"]+.2,E["pas"]+4.4,0); patin(E[2]-.4,E[2]); rueda_(E["p1"],E["p2"]-.2); patin(E["p1"]+.6,E["p1"]+2.6); pasos(E["p1"]+1.0,E["p2"]-.2,.2); rueda_(E["p2"],E["mon"]); salto_(E["mon"]-.3,-.2,.16); pasos(E["mon"]+.2,E["caec"],.10); cae(E["caec"]+.4); rueda_(E["caec"],E[3]); rueda_(E["p3"],E["arb"]); tocs(E["arb"],1,1.5); pon(E["arb"],boing(.5,150),.34,.3); pon(E["arb"]+.1,rui(1.2,1200,6000,2.5,6),.35,.4); bote(E["arb"]+.8,.8); salto_(E["pie"]); rueda_(E["pie"],E["pie"]+1.4,-.4); rueda_(E[4],E["lan"]); pon(E["lan"],bar(300,1100,.9),.12,.2); chapuzon(E["spl"])""")
