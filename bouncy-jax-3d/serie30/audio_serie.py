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

def panza(t,l=.9): x=np.arange(int(l*SR))/SR; f=85+38*np.sin(2*np.pi*3.1*x)+22*np.sin(2*np.pi*7.3*x); pon(t,np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*11*x))*np.minimum(1,x*15)*np.minimum(1,(l-x)*10),.42); [pon(t+i*.16,glu(190+40*(i%3)),.22) for i in range(int(l/.16))]
def pio(t,n_=4): [pon(t+i*.17,bar(2600+300*(i%2),3700,.07)+bar(3500,2500,.07),.085,.35) for i in range(n_)]
def mastica(t,l): [pon(k,rui(.07,700,4500,38),.50,.05) for k in np.arange(t,t+l,.17)]
def rechina(t,l=1.0): x=np.arange(int(l*SR))/SR; f=330+160*x/l+30*np.sin(2*np.pi*9*x); pon(t,np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*23*x))*np.minimum(1,x*20)*np.minimum(1,(l-x)*12),.035,.2); pon(t,rui(l,200,900,.5,10),.10,.2)
def burbs(t,n_=12): pon(t,rui(.35,700,7000,9),.7); [pon(t+.15+i*.11,glu(500+90*((i*5)%7)),.16,(-1)**i*.4) for i in range(n_)]
FX.update(
s11="""patin(.3,1.6); pasos(.5,1.9,.2,.1); pon(T["d1"],bar(500,900,.2),.08,.05)
for k in(0,.40): pon(E["vu"]+k,rui(.9,500,2600,.5,6),.22,-.2+.5*k)
salto_(E["sa"],-.2); cae(E["sa"]+.55); salto_(E["sa"]+.4,.1,.15); cae(E["sa"]+1.05)
for i in range(8): pon(E["or"]+i*.23,bar(400+150*(i%2),650+150*(i%2),.12),.08,.2)
bril(T["b7"]+.3); panza(E["ru"]); panza(E["ru2"],.7)""",
s12="""patin(.3,1.6); panza(T["b0"]+.8,.7); mastica(E["co1"]+.35,.5); pon(T["d0"]-.05,rui(.3,500,4000,8),.6); pasos(E["zz"],E["zz"]+.1); morder(E["co2"]+.3); mastica(E["co2"]+.4,.4); [morder(E["cc"]+k,.7,.35) for k in(0,.35,.7)]; mastica(E["cc"]+.1,1.1)
for i in range(6): pon(E["ro"]+i*.12,rui(.07,200,1500,45),.35,.6-.1*i)
mastica(E["co3"]+.35,.7); bril(E["am"]+.3); [plop(T["d3"]+.7+.32*i,.5) for i in range(3)]; mastica(T["d3"]+1.0,.8)
for i,q in enumerate(("g1","g2","g3")): pon(E[q],bar(140+30*i,460+60*i,.32),.34); pon(E[q]+.25,rui(.35,50,500,10),.8)""",
s13="""patin(.3,1.6); [cae(T["d0"]+k) for k in(.1,.55)]
for k in(.05,.42,.78): q=E["em"]+d["b4"]*k; pon(q,rui(.25,60,600,12),1.0); rechina(q,.3)
pon(T["c1"]-.4,boing(.5,120),.3)
for i in range(9): pon(E["cos"]+i*.14,rui(.09,2500,8000,20),.16)
pon(E["ach"]+.05,rui(max(.2,E["bur"]-E["ach"]-.1),900,4000,.0,2),.14); pon(E["bur"],rui(.6,60,900,6),1.0); burbs(E["bur"],14); pon(E["chi"],bar(900,260,.5),.22); plop(E["chi"]+.5,1.1); rechina(E["ab"],1.3); bril(E["ab"]+.5); salto_(T["d2"],.05)""",
s14="""patin(.3,1.6); pasos(E["va"],E["va"]+1.1,.2); pon(E["va"],rui(.3,80,500,9),.5)
burbs(E["bur"],14); bril(E["bur"]+.5); bril(E["bur"]+1.3); rechina(E["ab"]-.05,.6); pon(E["ab"]+.5,rui(.2,90,700,16),.8); bril(E["ab"]+.4); pon(E["ab"]+.5,rui(.5,2500,8000,5,20),.18); pon(E["no"],bar(500,240,.45),.10); pon(T["b12"]-.1,rui(.25,2500,9000,8,60),.18)""",
s15="""patin(.3,1.6); pon(1.7,rui(.4,2500,8000,6,20),.18); pon(E["pi"],rui(.4,100,900,5,10),.6); pon(T["b3"]-.1,rui(.3,60,600,12),.9); pasos(T["c0"]+.4,T["b3"]+.4,.16,.2); salto_(E["ar"]+.2,.3); salto_(E["ar"]+.8,.3)
pio(E["pio"],4); pio(T["b6"]-.15,2); pon(T["d0"]+.05,bar(900,1500,.15),.07); pon(T["c1"]+.3,rui(1.4,2500,9000,1.2,6),.24,.2); [pon(T["c2"]+i*.13,rui(.05,900,6000,60),.55,.2) for i in range(4)]
pon(E["te"]-.4,rui(.45,900,6000,2,8),.35); plop(E["te"]+.35,.9); pon(E["te"]+.4,rui(.2,150,1200,16),.7); bril(E["te"]+.4); pio(E["pio2"],6); pon(E["un"]-.3,rui(.3,2500,8000,6,20),.2); plop(E["un"],1.0); bril(E["un"]+.1); bril(E["un"]+.6); salto_(T["d2"],.1)""")

def xil(t,k,g=.30): f=440*2**((([60,62,64,65,67,69,72][k]+12)-69)/12); x=np.arange(int(1.1*SR))/SR; pon(t,(np.sin(2*np.pi*f*x)*np.exp(-4.5*x)+.35*np.sin(2*np.pi*3.93*f*x)*np.exp(-13*x)+.15*np.sin(2*np.pi*2*f*x)*np.exp(-7*x))*np.minimum(1,x*900),g,-.4+.13*k); pon(t,rui(.05,200,2500,50),.35)
def aletea(a,b,g=.45): [pon(k,rui(.085,140,1100,26),g*(.75+.25*np.sin(k*40)),.1) for k in np.arange(a,b,.115)]
def fuuu(a,l): pon(a,rui(l,300,2600,.4,6),.40,.3)
FX.update(
s16="""patin(.3,1.6); aletea(E["v1"]-1.0,E["c1"]-.05); cae(E["c1"]); aletea(E["v2"]-1.1,E["c2"]-.5,.5); fuuu(T["c2"],1.0); pon(E["c2"]-.45,bar(1100,260,.45),.12); cae(E["c2"]); pon(E["c2"]+.02,boing(.55,130),.32)
aletea(E["v3"]-.3,E["v3"]+1.6,.5); aletea(E["v3"]+1.6,E["preg"],.16); pon(E["v3"],bar(300,1300,.8),.12); bril(E["v3"]+.5); [pon(k,rui(.7,400,1800,2.0,3),.18,.3) for k in np.arange(E["v3"]+1.5,T["d3"],1.9)]""",
s17="""patin(.3,1.6); aletea(.3,E["cae"],.13); pasos(E["sub"],E["sub"]+1.0,.14,.15); pon(E[2]+.6,rui(.3,60,800,12),.8); pasos(T["b5"]-.5,T["b5"]-.05,.12,.15); pon(T["c0"],rui(.5,900,5000,4,8),.25,.3); pon(T["b7"]-.3,rui(.5,900,5000,4,8),.28)
pon(E["cae"],bar(1300,350,.75),.13); pon(E["b1"],boing(.8,95),.55); pon(E["b1"]+.02,rui(.3,80,900,9),.8); salto_(E["b1"]+.15,0,.14); pon(E["b2"],boing(.6,110),.42); pon(E["b3"],boing(.5,120),.30); bril(E["b3"]+.1)
for i in range(7): pon(E["som"]+.2+i*.62,rui(.55,60,900,3,8),1.0,.6-.2*i)
pon(E["som"]+.4,rui(3.6,150,1200,.3,1),.24)""",
s18="""patin(.3,1.6); cae(T["b2"]+.25); [plop(E[k]+.5,.7) for k in("i1","i2")]; [plop(E["i3"]+.5+.12*i,.35) for i in range(10)]; rechina(E["ap"],.8); plop(E["pop"],1.6); pon(E["pop"],boing(.6,110),.4); pon(E["pop"],rui(.4,60,900,8),1.0); [bote(E["pop"]+.8+.35*i,.6/(i+1),.3) for i in range(3)]
pon(T["b7"]+.1,rui(.5,400,3000,4,6),.35,.3); [plop(E[k]+1.25,.8) for k in("a2","a3","a4","a5")]; pon(E["ci"]+.2,rui(.12,300,3000,30),.9); pon(E["ci"]+.24,bar(1500,1900,.05),.12); bril(E["ci"]+.25)
[pon(E[k]+.13*i,rui(.10,150,1400,28),.60,.05) for k in("mu","mu2") for i in range(5)]; pon(T["d1"]+.1,bar(500,900,.2),.07)""",
s19="""patin(.3,1.6); [pon(1.8+.13*i,rui(.10,150,1400,28),.5) for i in range(int((E["sale"]-2.0)/.13))]; plop(E["sale"]+.1,1.2); pio(E["sale"]+.35,5); aletea(T["b2"]-.2,E[2],.22)
pon(E[2],rui(E["preg"]-E[2]+2,300,1500,.0,1),.045,.0)
for a,k in PIS: xil(a,k); salto_(a-.32,0,.05)
pon(E["mal"]+.06,boing(.5,150),.35)""",
s20="""patin(.3,1.6); pon(.2,rui(E[2]-.3,300,1500,.0,1),.045); pio(E["ca"]-.2,7); aletea(E["ca"],E["nota"],.22); xil(E["nota"],6,.42); bril(E["nota"]+.1); pasos(T["b3"]+.2,E[2],.17); pasos(E[2],E[2]+.9,.17)
for a,b in((T["b7"]+.5,T["d0"]+d["d0"]),(E["cara"]+.6,T["d1"])):
    for k in np.arange(a,b,.21): pon(k,bar(170,120,.12),.16,-.3+.6*((k*10)%2)/2)
for i in range(3): pon(E["cara"]+.05+i*.45,boing(.35,200+70*i),.24,-.2)
rechina(E["ab"],.9); pon(E["ab"],rui(1.0,60,700,2.0,6),.9); bril(E["ab"]+.5); [pon(T["c0"]+1.1*i+.9,bar(1500,900,.10),.05,.2) for i in range(3)]""")

def ronca(t,g=.55): x=np.arange(int(1.0*SR))/SR; pon(t,rui(1.0,70,520,.5,4)*(.5+.5*np.sign(np.sin(2*np.pi*27*x)))*np.sin(np.pi*x),g,.15); pon(t+1.15,rui(.7,900,3200,1.5,4),g*.16,.15)
def olas(a,b,g=.10): pon(a,rui(b-a,200,1400,.0,1)*(.6+.4*np.sin(2*np.pi*.23*np.arange(int((b-a)*SR))/SR)),g)
def trueno(t,g=1.0): pon(t,rui(1.9,35,300,1.6,30),1.3*g); pon(t,rui(.25,300,2500,16),.5*g)
def pisoton(t,g=1.0): pon(t,rui(.6,30,220,6,60),1.5*g); pon(t,bar(95,38,.35),.6*g)
def tocg(t,g=1.0): [(pon(t+q,rui(.22,60,900,16,60),1.5*g),pon(t+q,bar(190,95,.14),.7*g)) for q in(0,)]
FX.update(
s21="""patin(.3,1.6); pon(E["abr"]+.42,rui(.35,300,2200,8),.45); bril(E["abr"]+.5); [pon(k,bar(170,120,.12),.12,-.3+.6*((k*10)%2)/2) for k in np.arange(E["cos"]+.6,E[4],.21)]; rechina(E["ab"],.9); pon(E["ab"],rui(1.0,60,700,2.0,6),.9); pon(E["ab"]+1.0,rui(E["preg"]-E["ab"]+1,120,700,.0,2),.06)""",
s22="""patin(.3,1.6); pasos(T["b1"]+d["b1"],E[2],.17); olas(E[2],DUR-1,.05); [pon(E[2]+1.3+2.9*i,bar(1500,2100,.05),.09,.5*(-1)**i) for i in range(int((DUR-E[2]-3)/2.9))]; pon(E["toc"]+.1,boing(.35,260),.25); pon(E["b1"],rui(.3,500,6000,8),.8); burbs(E["b1"]+.1,3); bril(E["b1"]+.6); burbs(E["b2"],16); bril(E["b2"]+.6); bril(E["b2"]+1.3); [plop(E["ojo"]+q,.6) for q in(0,)]""",
s23="""olas(0,DUR-1,.05); bril(E["luz"]); [ronca(k) for a,b in((E["z1"]+.7,E["w2"]-.5),(E["z2"]+.7,E[3]+2.2),(E["z3"]+.7,DUR-2.5)) for k in np.arange(a,b,2.4)]; pon(E["w2"],boing(.4,150),.3); [pon(E["cos"]+.13*i,bar(700,900,.06),.05) for i in range(6)]
for i,a in enumerate(GOLP): pon(a,rui(.28,50,420,11,60),1.5,.3); pon(a+.12,rui(.10,200,1200,26),.6,.3)
pon(E["w3"],boing(.5,130),.36); bril(T["o2"]+.6)""",
s24="""patin(.3,1.5); pon(E["lle"],bar(500,1700,.9),.10); bril(E["lle"]+.9); [xil(E["cam"]+.22*i,i,.24) for i in range(6)]; [xil(E[k],i,.34) for i,k in enumerate(("s1","s2","s3"))]; [salto_(E[k]-.35,0,.07) for k in("s1","s2","s3")]; aletea(E["sd"],E["sd"]+.6,.4); [pon(E["cas"]+.18*i,bar(500+60*(i%2),700,.10),.09,-.2) for i in range(6)]; [salto_(T["b10"]+q,0,.06) for q in(-.1,.0,.1)]; fuuu(E["sop"]-.05,1.0); pon(E["sop"]+1.1,bar(420,240,.30),.10)""",
s25="""xil(E["pre"],6,.40); bril(E["pre"]+.1); olas(E[2],E["tor"],.07); [salto_(E["sub"]+q,0,.08) for q in(0,.35,.6)]; [pon(E["sub"]+q+.55,rui(.2,80,700,14),.7) for q in(0,.35,.6)]; [fuuu(k,1.3) for k in np.arange(E["sop"],E["tor"]-.8,1.2)]
trueno(E["tor"]+.05); trueno(E["tor"]+2.6,.7); trueno(E["vue"]-.4,.8); pon(E["tor"],rui(E["vue"]+1.4-E["tor"],800,7000,.0,1),.13); pon(E["tor"],rui(E["vue"]+1.4-E["tor"],200,900,.0,1),.22); aletea(E["vue"],E["vue"]+1.3,.4); pon(E["vue"],bar(400,1300,1.2),.10); olas(E[5],DUR-1,.07)""",
s26="""olas(0,DUR-1,.07); plop(E["ove"],1.2); pon(E["ove"]+.5,np.sign(bar(330,300,.55))*(.6+.4*np.sin(2*np.pi*11*np.arange(int(.55*SR))/SR)),.05,.3); pon(E["nad"],rui(.6,300,3000,5),.7,.3); [pon(E["k1"]+q,rui(.09,250,2200,34),1.3,-.2) for q in(.1,.45)]; [pon(E["k1"]+q,bar(620,520,.06),.25,-.2) for q in(.1,.45)]; [pon(E["k2"]+q,rui(.09,250,2200,34),.8,.4) for q in(.1,.45)]; [pon(E["k2"]+q,bar(620,520,.06),.15,.4) for q in(.1,.45)]; plop(E["pop"],1.2); bril(E["pop"]+.15); aletea(E["vue"],E["vue"]+.8,.5); [tocg(E["k3"]+q,1.0) for q in(0,.65)]; olas(E["k3"],E["k3"]+3,.16)""",
s27="""olas(0,E[2],.09); olas(E[2],DUR-1,.05); pasos(E[2],E[2]+.7,.17); [xil(E["eco"]+d["c1"]+.05+.28*i,5-2*i,.16/(i+1)) for i in range(3)]; salto_(T["c2"]-.45,0,.08); pon(T["c2"],rui(.3,600,5000,12),.6); salto_(E["sal"],0,.08); pon(E["sal"]+.55,rui(.3,600,4000,12),.5); [pon(T["d1"]+.12*i,rui(.06,1500,5000,40),.22) for i in range(4)]; bril(T["d0"]+.1)
for i in range(3): pon(E["osc"]+i*.55,rui(.5,60,900,3,8),1.0,.5-.4*i)
pon(E["osc"],rui(3.4,120,900,.3,1),.24); [pisoton(E["ate"]+q,g) for q,g in((0,1.0),(.5,.7))]""",
s28="""olas(0,DUR-1,.05); pon(E[1],rui(E[2],60,260,.0,1)*(.5+.5*np.sin(2*np.pi*.4*np.arange(int(E[2]*SR))/SR)),.22); pon(E["ver"],bar(200,90,.5),.3); pisoton(E["ver"],.8); pasos(T["c1"],T["c1"]+.6,.11); [pon(E["ver"]+1.8+1.7*i,bar(1300,800,.12),.05,.3) for i in range(6)]; [tocg(E[k]+q,1.0) for k in("m1","m2") for q in(0,.38)]; [pon(E["k1"]+.25+q,rui(.09,250,2200,34),1.0,-.1) for q in(0,.36)]; bril(T["d1"]+.2)""",
s29="""olas(0,DUR-1,.05); aletea(E["vue"],E["abr"],.55); pon(E["abr"],rui(.4,150,1500,8),.7); bril(E["abr"]+.05); bril(E["abr"]+.7); [pon(T["c1"]+.5*i,bar(900,1300,.12),.05,-.3) for i in range(3)]; bril(T["m2"])""",
s30="""olas(0,E[2],.05); [pon(k,rui(.38,70,800,5,10),.85) for k in np.arange(E[2],E[3],.77)]; pon(E[2],rui(E[3]-E[2],300,1800,.0,1),.10); pisoton(E[3]+.1,.6); [pon(T["b6"]+.15*i,rui(.05,900,5000,50),.35,(-1)**i*.5) for i in range(14)]; bril(T["c2"]-.2); [pon(k,rui(.05,1000,5000,45),.30,(-1)**i*.4) for i,k in enumerate(np.arange(T["b7"]+.5,E["bai"],.13))]; [pon(q,bar(400,1500,.35),.08,(-1)**i*.4) for i,q in enumerate((T["b7"]+.2,T["b9"]+.3))]
[pon(k+.1*i,rui(.10,700,4500,28),.45,.3) for k in(E["mov"],T["b12"]+.3) for i in range(6)]; plop(E["hue"],1.3); bril(E["hue"]+.2); [pon(E["preg"]+1.0+.12*i,rui(.09,150,1400,28),.4,.2) for i in range(5)]""")
