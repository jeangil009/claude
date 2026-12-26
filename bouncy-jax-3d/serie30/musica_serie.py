# melodia propia de la serie: H (tema del huevo), Q (misterio), final siempre con la pregunta en suspenso
H=[(67,.5),(72,.5),(76,1),(74,.5),(72,.5),(79,1),(77,.5),(76,.5),(74,1),(71,.5),(74,.5),(72,1)]
Q=[(69,1),(72,.5),(76,1.5),(75,1),(74,1),(72,.5),(69,1.5),(68,1)]
def misterio(a,b,g=.8): tema(a,b,["Am","F","Dm","Em"][:max(1,min(4,round((b-a)/2)))],("arpa","pizz"),Q,4,62,g=g)
def toc(t,v=112):
    for q in(0,.15): n(9,t+q,77,.08,v); n(3,t+q,43,.12,86)
def suspenso(): sec(E["preg"]-.05,DUR-1.1,["Am","F","G"],("arpa","cuer"),.8); mel(4,E["preg"]+.1,.42,[(69,1),(72,1),(76,1),(79,2.5)],66)
def cierre():                                                  # termina en suspenso, no en final feliz
    f=DUR-1.0; calla(f-.02,9e9)
    for i,k in enumerate((43,59,62,65,71,74,79)): n(1,f+i*.05,k,.9,74); n(2,f,k,.8,46)
    toc(f+.05,96)
def carrera(a,b,k=0): tema(a,b,(["C","G","Am","F"]*3)[:max(2,round((b-a)/1.35))],("pizz","ritmo palmas","ritmo"),[(76,.25),(77,.25),(79,.5),(76,.5),(72,.5),(74,.25),(76,.25),(77,.5),(74,.5),(71,.5)],10,86,o=k)
def s01():
    tema(0,E["tro"],["C","F","G"],A,H); tambor(E["tro"],80); triste(E["tro"]+.4); misterio(E[2],E["flo"]); brillo(E["flo"]+.4); tema(E["flo"]+.7,E[3],["F","C"],("cuer","tromp","arpa"),H,4,74); tema(E[3],E["pat"],["C"],A,H); baja(E["pum"],88,8); tema(E["pum"]+.5,E["mue"],["F","G"],A,H[4:]); misterio(E["mue"]+.7,E[4]); tambor(E["mue"],70); sube(E["mu2"],E["mu2"]+1.0,60); misterio(T["b7"],E["preg"]-.1); suspenso()
def s02():
    tema(0,E[2],["C","Am","Dm","G"],A,H,g=.9); tema(E[2],E["gorro"],["C","G"],A,H); sube(E["gorro"]+.5,E["vuela"]-.1,60); baja(E["vuela"],91,8); carrera(E[3],E["buf"]+2.0); triste(E["buf"]+2.2); tema(E[4],E["abz"],["F","G"],A,H); tema(E["abz"],E["ya"],["C","F","C"],S_,[(76,1),(79,1),(84,2),(81,1),(79,1),(77,2)],4,72); brillo(E["ya"]); tema(E["ya"]+.3,E[5]-.1,["C"],A,H); toc(E["toc"]); misterio(E["toc"]+.8,E["toc2"]-.1,.7); toc(E["toc2"]); misterio(E["toc2"]+.7,E["preg"]-.1,.7); suspenso(); calla(E["toc3"]-.1,E["toc3"]+.6); toc(E["toc3"])
def s03():
    tema(0,E[2],["C","F","G","C"],A,H,g=.9); misterio(E["r1"]+.7,T["c2"],.6); [toc(E[k]) for k in("r1","r2")]; misterio(E["r2"]+.6,E["r3"]-.3,.6); [n(9,E["r3"]+.3*i,77,.08,112) for i in range(3)]; [n(3,E["r3"]+.3*i,43,.12,86) for i in range(3)]; tema(E[3],E["mus"]-.05,["G"],A,H); w=E["mus"]; b=.5
    i=0                                                       # fiesta: compas exacto con el baile (0,5 s por tiempo)
    while w+i*b<E["alto"]:
        t=w+i*b; a=AC[["C","F","G","C"][(i//4)%4]]; n(8,t,a[0]-(12 if a[0]>47 else 0),.3,96); n(9,t,36,.1,96); n(9,t+b/2,42,.05,70); n(9,t+b/2,82,.05,60)
        if i%2: n(9,t,39,.1,86)
        for k in a[1:]: n(3,t+b/2,k,.15,76)
        i+=1
    J=[(72,.5),(76,.5),(79,1),(77,.5),(81,.5),(84,1),(83,.5),(79,.5),(74,1),(76,.5),(74,.5),(72,1)]; mel(10,w,b,J*int((E["alto"]-w)/(b*8)),96); calla(E["alto"],E["luz"]); brillo(E["luz"]+.2); tema(E["luz"]+.4,E["preg"]-.1,["F","G","Am","F"],S_,Q,4,70); suspenso()
def s04():
    tema(0,E["azul"],["C","G"],A,H,g=.85); triste(E["azul"]+.2); tema(E["azul"]+.6,E[2],["Am","Dm"],S_,Q,5,66,g=.8); tema(E[2],E["bai"],["G"],A,H); carrera(E["bai"],E["ama"]); brillo(E["ama"]); tema(E["ama"]+.3,E[3],["C","F"],("cuer","tromp","arpa"),H,4,74); tema(E[3],E["cos"],["C"],A,H); sube(E["cos"],E["rojo"]-.1,60); tambor(E["rojo"]); triste(E["rojo"]+.6); sec(T["b8"],E["cal"],["Dm"],("cuer",),.7); brillo(E["cal"]); tema(E["cal"]+.4,E["mue"],["C","F","G","C"],("arpa","cuer"),[(76,2),(79,1),(77,1),(74,2),(72,2)],0,64,g=.7); misterio(E["mue"],E[5]-.1,.7); tema(E[5],E["des"],["Am"],("pizz",),Q,5,66); tambor(E["des"]+.2,80); misterio(E["des"]+.5,E["preg"]-.1); suspenso()
def s05():
    tema(0,E["pas"],["Am","G"],A,Q,5,76); carrera(E["pas"]+.2,E["p2"]-.1); carrera(E["p2"],E["caec"]-.05,2); baja(E["caec"],91,8); carrera(E["p3"],E["arb"]-.05); tambor(E["arb"]); tema(E["arb"]+.3,E["pie"],["G"],("pizz",),H); baja(E["pie"]+.3,88,8); triste(E["pie"]+1.0); carrera(E[4],E["lan"]); sube(E["lan"],E["spl"]-.05,64,2); calla(E["spl"]-.02,E["spl"]+1.2); misterio(E["spl"]+1.2,E["preg"]-.1,.6); suspenso()
def s06():
    tema(0,E["sale"]-.7,["Am","F","G"],A,Q,5,72,g=.8); sube(E["sale"]-.7,E["sale"],60,2); brillo(E["sale"]+.1); tema(E["sale"]+.4,E[2],["C","F","G"],A,H); tema(E[2],E["so1"],["F","G"],("arpa","cuer"),H,0,70); carrera(E["so1"],E["so2"]-.1); carrera(E["so2"],E["lle"]-.05,2); tema(E[3],E[4]-.1,["C","G","C"],S_,[(76,1),(79,1),(84,2),(81,1),(79,1),(77,2)],4,74); misterio(E[4],T["b10"]-.1); tambor(T["b10"],80); misterio(T["b10"]+.6,E["preg"]-.1); suspenso()
def s07():
    D=[(57,.5),(0,.5),(60,.5),(0,.5),(59,.5),(0,.5),(56,1)]; tema(0,E["gor"],["C","F"],A,H,g=.9); brillo(E["gor"]); tema(E["gor"]+.4,E["den"],["Am","Dm","Am","Dm"],("pizz",),D,5,80); tema(E["den"]+.1,E[3]-.1,["C","F","G","C"],A,H); tema(E[3],E["h3"],["Am","Dm","Am"],("pizz","ritmo"),D,5,82); triste(E["h3"]+.3); misterio(E["h3"]+1.6,E[4]-.1,.6); sec(E["som"],T["b11"]-.1,["Am","Dm","F"],("cuer","tromp"),1.0); mel(8,E["som"],.4,[(33,2),(33,2),(38,2),(38,2),(41,2)],96); tambor(E["som"]+.5,80); tambor(E["som"]+2.0,95); misterio(T["b11"],E["preg"]-.1,.7); suspenso()
def s08():
    NA=("arpa","cuer"); L=[(76,2),(79,1),(77,1),(74,2),(72,2)]; tema(0,E[2],["C","F","G","C"],A,H,0,72,g=.8); tema(E[2],E["cae"]-.05,["F","C"],NA,L,0,62,g=.7); baja(E["cae"],84,7); tema(E["cae"]+.5,E[3],["G","C"],("pizz",),H,g=.8); tema(E[3],T["b5"]-.05,["F","C"],NA,L,0,62,g=.7); tema(T["b5"],E["d3"],["G"],A,H,g=.8); tema(E["d3"],E["cr1"]-.1,["F","C"],NA,L,0,56,g=.6); [n(9,E[k],q,.3,v) for k,q,v in(("cr1",76,100),("cr2",76,112),("cr3",41,90))]; tambor(E["cr2"]+.05,60); misterio(E["cr2"]+.6,E["cr3"]-.1,.8); misterio(E["cr3"]+.5,E["preg"]-.1,.8); suspenso()
def s09():
    R=[(79,.25),(76,.25),(79,.25),(76,.25),(81,.5),(77,.5),(74,.25),(77,.25),(74,.25),(71,.25),(72,1)]; tema(0,E["r1"],["C","G"],A,H,g=.9); carrera(E["r1"],E[2]-.1); tema(E[2],T["b4"]-.3,["C","F","Dm"],("pizz",),H,g=.8); [n(9,T["b4"]+d["b4"]+q,k,.15,v) for q,k,v in((0,38,90),(.16,38,70),(.34,49,80))]; tema(E["j1"]+.5,E[3]-.05,["C","G"],A,R,10,86); tema(E[3],T["c2"]-.1,["F","C","G"],A,R,5,84); tema(T["c2"],E[4]-.1,["C","F","G","C"],A,R,10,84); sube(E[4]+.1,E["pat"]-.05,55); brillo(E["pat"]); tambor(E["pat"],70); tema(E["pat"]+.4,T["b10"]-.1,["F","G"],A,H); misterio(T["b10"],E["preg"]-.1); suspenso()
def s10():
    tema(0,T["b1"],["C","F"],A,H,g=.9); carrera(T["b1"],E[2]-.05); sube(E["cr"],E["pum"]-.1,48); tambor(E["pum"]); n(9,E["pum"],49,1,90); brillo(E["pum"]+.1); tema(E["pum"]+.4,E[3]-.1,["C","G","Am","F"],("cuer","tromp","arpa","ritmo"),H,4,82); tema(E[3],E["ach"]-.05,["F","C"],("arpa","cuer"),H,0,68,g=.8); sube(E["ach"],E["bur"]-.1,64); brillo(E["bur"]); tema(E["bur"]+.3,E[4]-.1,["C","F","G"],A,H); tema(E[4],E["abz"]+.4,["C","G"],A,H); tema(E["abz"]+.5,T["b9"]-.1,["F","C"],S_,[(76,1),(79,1),(84,2)],4,72); baja(T["b9"],88,7); tema(T["b9"]+.5,E[5]-.1,["G","C"],("pizz",),H); misterio(E[5],E["preg"]-.1,.7); suspenso()
K=[(72,.5),(76,.5),(79,.5),(76,.5),(77,.5),(74,.5),(71,1),(72,.5),(76,.5),(84,1),(79,1)]   # tema de Chispa
def s11():
    tema(0,T["b1"]-.1,["C","F"],A,H,g=.9); tema(T["b1"],E[2]-.1,["F","G"],("arpa","cuer"),K,0,66,g=.8); tema(E[2],E["vu"]-.05,["C","F","G"],("pizz","ritmo"),K,5,84); sube(E["vu"],E["vu"]+.9,64); baja(E["vu"]+1.2,84,7); sube(E["sa"]-.3,E["sa"],67,2); tema(E["sa"]+.7,E[3]-.1,["C","F","G"],("pizz","ritmo palmas"),K,10,84); tema(E[3],E["ru"]-.1,["F","G","C","Am"],S_,H,4,74); tambor(E["ru"],100); misterio(E["ru"]+.9,E["ru2"]-.1,.7); tambor(E["ru2"],80); tema(E["ru2"]+.6,E["preg"]-.1,["Am","Dm"],("pizz",),K,5,72,g=.8); suspenso()
def s12():
    tema(0,E[2],["C","F","G"],A,H,g=.9); tema(E[2],T["d0"]-.5,["C","G"],("pizz","ritmo"),K,5,80); baja(T["d0"],79,7); tema(E["zz"],T["d1"]-.5,["F","G"],("pizz","ritmo"),K,5,80); baja(T["d1"],77,7); tema(T["c0"],E[3]-.1,["C","F"],("pizz","ritmo"),K,10,80); misterio(E[3],E["ro"]-.1,.6); brillo(E["ro"]+.6); tema(T["b7"],E["am"]-.05,["G"],("arpa","cuer"),H,0,70,g=.7); brillo(E["am"]+.3); tema(E["am"]+.5,E[4]-.1,["C","F","G","C"],("arpa","cuer","ritmo palmas"),K,10,88)
    for i,q in enumerate(("g1","g2","g3")): sube(E[q]-.1,E[q]+.3,55+5*i,2); tambor(E[q]+.25,76+12*i)
    misterio(E["g3"]+.5,E["preg"]-.1,.8); suspenso()
def s13():
    tema(0,E[2]-.1,["C","F","G"],("tromp","cuer","ritmo"),H,7,84); tema(E[2],E["em"]-.05,["Am","F"],("pizz",),K,5,76)
    for k in(.05,.42,.78): tambor(E["em"]+d["b4"]*k,80+30*k)
    baja(T["c1"]-.3,79,7); tema(T["c1"]+.3,E[3]-.1,["Dm","G"],("pizz",),K,5,74,g=.8); tema(E[3],E["cos"]-.1,["C","F"],A,H,g=.9); tema(E["cos"],E["ach"]-.05,["G","Am"],("pizz","ritmo"),K,10,78); sube(E["ach"],E["bur"]-.1,62); tambor(E["bur"],112); brillo(E["bur"]+.1); tema(E["bur"]+.5,E["ab"]-.1,["C","F"],A,K,10,82); misterio(E["ab"],E["preg"]-.1,.9); brillo(E["ab"]+.5); suspenso()
def s14():
    tema(0,E[2]-.1,["Am","F","G"],A,Q,5,72,g=.8); misterio(E[2],E["bur"]-.2,.9); brillo(E["bur"]); tema(E["bur"]+.3,E[3]-.1,["C","F","G"],("arpa","cuer"),H,0,72); misterio(E[3],E["ab"]-.4,.8); sube(E["ab"]-.4,E["ab"]+.1,60); brillo(E["ab"]+.3); tema(E["ab"]+.7,E["no"]-.1,["C","F","G","Am","F","G"],S_,H,4,78); baja(E["no"],82,7); tambor(E["no"]+.1,70); misterio(E["no"]+.6,E["preg"]-.1,.8); suspenso()
def s15():
    tema(0,E[2]-.1,["C","G"],A,H,g=.9); tema(E[2],T["b4"]-.2,["Am","Dm","G"],("pizz","ritmo"),K,5,78); sube(T["b4"]-.2,T["b4"]+.3,67,2); brillo(T["b4"]+.3); tema(E[3],T["b8"]-.1,["F","C","G"],("arpa","cuer"),K,10,74); misterio(T["b8"],T["b9"]-.1,.6); tema(T["b9"],T["c3"]-.05,["C","F","G"],("pizz","ritmo palmas","ritmo"),K,10,84); sube(T["c3"],E["te"],60); brillo(E["te"]+.3); tema(E["te"]+.6,E[5]-.1,["C","F","G"],A,H); sube(E["un"]-.4,E["un"],65,2); tambor(E["un"],96); brillo(E["un"]+.1); tema(E["un"]+.4,E["preg"]-.1,["C","F","G","C"],S_+("ritmo",) if isinstance(S_,tuple) else S_,H,4,82); suspenso()
def s16():
    tema(0,E[2]-.1,["C","F","G"],A,H,g=.9); tema(E[2],T["d0"]-.1,["C","G"],("pizz","ritmo"),K,5,80); sube(E["v1"]-.1,E["v1"]+.5,60); baja(E["c1"]-.4,84,8); tambor(E["c1"],96); tema(E["c1"]+.6,E[3]-.1,["Dm","G"],("pizz",),K,5,72,g=.8); tema(E[3],E["v2"]-.1,["C","F"],("pizz","ritmo"),K,5,82); carrera(E["v2"],E["c2"]-.4); baja(E["c2"]-.4,88,8); tambor(E["c2"],104); tema(T["b10"]-.1,E[4]-.05,["F","G"],S_,H,4,76); sube(E["v3"]-.2,E["v3"]+.7,55,2); brillo(E["v3"]+.5); tema(E["v3"]+.8,T["d3"]-.15,["C","F","G","C"],("cuer","tromp","arpa","ritmo"),H,7,86); misterio(T["d3"],E["preg"]-.1,.7); suspenso()
def s17():
    tema(0,E[2]-.1,["Am","F","G"],A,Q,5,74,g=.8); tema(E[2],T["b4"]-.1,["C","G"],("pizz",),K,5,80); baja(T["b4"],79,6); sube(T["b5"]-.1,T["b5"]+.3,67,2); tema(T["b5"]+.4,T["b8"]-.1,["F","C","G"],("pizz","ritmo"),K,5,82); sube(T["c1"],E["cae"]-.05,56); baja(E["cae"],91,10)
    for k,v in(("b1",112),("b2",92),("b3",80)): tambor(E[k],v)
    brillo(E["b1"]+.1); tema(E["b1"]+.4,E[4]-.1,["C","F","G","C"],("tromp","pizz","ritmo palmas","ritmo"),K,10,88); sec(E["som"],E["preg"]-.1,["Am","Dm","F"],("cuer","tromp"),1.0); mel(8,E["som"],.4,[(33,2),(33,2),(38,2),(38,2),(41,2)],96); tambor(E["som"]+.5,80); tambor(E["som"]+2.0,95); suspenso()
def s18():
    tema(0,E[2]-.1,["C","F","G"],("tromp","cuer","ritmo"),H,7,82); tema(E[2],E["ap"]-.1,["C","G","Am","F"],("pizz","ritmo"),K,10,84); sube(E["ap"],E["pop"]-.05,50); tambor(E["pop"],112); baja(E["pop"]+.1,91,10); tema(T["b4"],E[3]-.1,["G"],("pizz",),K,5,72,g=.7); tema(E[3],T["c3"]-.1,["C","F","G","C","F","G"],A,H,g=.9); [brillo(T[k]) for k in("b9","b11")]; tambor(E["ci"]+.2,80); tema(E["ci"]+.4,E["mu"]-.1,["C","F","G"],("tromp","cuer","ritmo"),H,7,86); misterio(E["mu"]+.2,E["preg"]-.1,.8); suspenso()
def s19():
    misterio(0,E["sale"]-.1,.8); brillo(E["sale"]+.1); tema(E["sale"]+.3,E[2]-.1,["C","F"],A,K,10,80); tema(E[2],E["p1"]-.2,["F","G"],S_,H,4,78); tema(E["p1"]+.7,E["p2"]-.2,["C"],("arpa",),K,0,60,g=.6); tema(T["b6"],E["m1"]-.2,["F","G"],("arpa","cuer"),H,0,68,g=.7); baja(E["mal"]+.25,76,5); tema(T["b8"],E["m2"]-.2,["Dm","G"],("pizz",),K,5,66,g=.7); tema(T["d0"],E[4]-.1,["C","F"],A,K,10,82); misterio(E[4],E["preg"]-.1,.7); suspenso()
def s20():
    tema(0,E["ca"]-.1,["F","G"],("arpa","cuer"),H,0,68,g=.7); tambor(E["nota"],80); brillo(E["nota"]+.1); tema(E["nota"]+.4,E[2]-.1,["C","F","G"],("tromp","cuer","ritmo"),H,7,84); misterio(E[2],T["b6"]-.1,.8); tema(T["b6"],E["ab"]-.1,["C","G","C","F"],("pizz","ritmo palmas"),K,10,84); sube(E["ab"],E["ab"]+.8,50); tema(E["ab"]+.9,T["b10"]-.1,["F","G"],A,K,10,82); tema(E[4],E["preg"]-.1,["Am","F","Dm","G"],("cuer","arpa"),[(76,2),(74,2),(72,2),(71,2),(69,4)],4,56,g=.6); suspenso()
N9=[(72,1),(71,.5),(72,.5),(67,1.5),(69,.5),(67,2),(65,1),(64,.5),(65,.5),(62,3)]          # nana del oso
def nana(a,b,g=.8): tema(a,b,["C","F","G","C"][:max(1,min(4,round((b-a)/2)))],("arpa","cuer"),N9,4,60,g=g)
def tierno(a,b,L=("F","C","Dm","G"),v=70): tema(a,b,list(L)[:max(1,min(len(L),round((b-a)/1.8)))],("cuer","tromp","arpa"),H,4,v)
def s21():
    tema(0,E[2]-.1,["Am","F","Dm","G"],("cuer","arpa"),[(76,2),(74,2),(72,2),(71,2),(69,4)],4,58,g=.7); tema(E[2],E[3]-.1,["F","C","Dm","G"],("cuer","arpa"),H,4,64,g=.8); brillo(E["abr"]+.45); tierno(E["abr"]+.6,E["cos"]-.1,("F","C","G","C"),76); tema(E["cos"],E[4]-.1,["C","G"],("pizz","ritmo palmas"),K,10,84); sube(E["ab"],E["ab"]+.9,50); misterio(T["b10"],E["preg"]-.1,.8); suspenso()
def s22():
    tema(0,E[2]-.1,["C","Am","F"],A,Q,5,70,g=.8); misterio(E[2],E["toc"]-.1,.8); baja(E["toc"]+.1,84,5); tema(T["c1"],T["d0"]-.1,["Dm","G"],("pizz",),K,5,66,g=.7); brillo(E["b1"]+.4); tema(E["b1"]+.7,E[3]-.1,["F","G"],("arpa","cuer"),H,0,70,g=.8); sube(E["b2"]-.4,E["b2"]+.3,55,2); brillo(E["b2"]+.6); tierno(E["b2"]+1.0,E[4]-.1,("C","F","G","C"),80); misterio(E["ojo"],E["preg"]-.1,.9); suspenso()
def s23():
    misterio(0,E["luz"]-.1,.8); brillo(E["luz"]); tema(E["luz"]+.4,E["z1"]-.1,["C","F","G"],A,K,10,78); nana(E["z1"]+.2,E["w2"]-.1); tambor(E["w2"],70); tema(E["w2"]+.3,E["z2"]-.1,["F","G"],("pizz",),K,5,74); nana(E["z2"]+.2,E["cos"]-.1); tema(E["cos"],E[3]-.05,["C","G"],("pizz","ritmo"),K,10,82); nana(E[3],E["bum"]-.15,.6)
    for a in GOLP: tambor(a,104)
    brillo(E["w3"]+.2); tema(E["w3"]+.5,E[4]-.1,["C","F","G","C"],("cuer","tromp","arpa"),H,7,80); misterio(E[4],T["o5"]-.1,.8); sube(T["o5"],E["z3"],55); baja(E["z3"]+.1,84,8); suspenso()
def s24():
    tema(0,E["lle"]-.1,["C","Am"],("arpa","cuer"),Q,0,64,g=.7); brillo(E["lle"]+.2); brillo(E["lle"]+1.0); tierno(E["lle"]+1.1,E[2]-.1,("C","F","G"),78); [n(9,E["cam"]+.22*i,72+(0,4,7,12,16,19)[i],.3,88) for i in range(6)]; tierno(E["cam"]+1.5,E["s1"]-.3,("F","G"),74); [n(9,E[k],q,.4,100) for k,q in(("s1",72),("s2",76),("s3",79))]; tema(E["s1"]+.1,E["cas"]-.1,["C","F","G","C"],("arpa","pizz","ritmo"),K,10,78); sube(E["cas"]-.05,E["cas"]+.9,55); tema(T["b10"],E[4]-.1,["G"],("arpa","pizz"),K,10,76); triste(E[4]+.3); tema(E[4]+1.6,E["preg"]-.1,["Am","F"],("arpa","pizz"),Q,4,60,g=.7); baja(T["d3"]-.2,79,5); suspenso()
def s25():
    tema(0,T["b2"]-.1,["Am","F","G"],A,Q,5,68,g=.7); tema(T["b2"],E["pre"]-.05,["C","F"],("arpa","cuer"),[(76,1),(79,1),(84,1),(83,.5),(81,.5),(79,1)],4,84); sube(E["pre"]-.2,E["pre"]+.3,60,2); brillo(E["pre"]+.2); tierno(E["pre"]+.6,E[2]-.1,("C","G"),82); tierno(E[2],E["sub"]-.1,("F","C","G"),80); tema(E["sub"],E[3]-.1,["C","G"],("pizz","ritmo palmas"),K,10,84); tema(E[3],E["sop"]-.1,["F","C","G"],S_,H,4,74); carrera(E["sop"],E[4]-.1); tambor(E["tor"]+.1,100); sec(E["tor"],E["vue"]-.1,["Am","Dm","F"],("cuer","tromp"),1.0); mel(8,E["tor"],.35,[(33,2),(33,2),(38,2),(38,2),(41,2),(41,2)],96); [tambor(E["tor"]+1.4*i,88) for i in range(1,5)]; sube(E["vue"]-.2,E["vue"]+1.2,60); tema(E[5]+.3,T["c3"]-.1,["F","C"],("arpa","cuer"),H,0,64,g=.7); tambor(T["c3"]+d["c3"]+.1,70); suspenso()
def s26():
    tema(0,E[2]-.1,["Am","F","Dm","G"],("cuer","arpa"),Q,4,64,g=.8); misterio(E[2],E["ove"]-.1,.7); tambor(E["ove"],76); tema(E["ove"]+.3,T["b5"]-.1,["C","G"],("pizz","ritmo"),K,10,82); misterio(T["b5"],E["nad"]-.05,.7); baja(E["nad"],84,7); toc(E["k1"]+.1); toc(E["k2"]+.1,100); tema(E["k1"]+1.0,T["b8"]-.1,["F","G"],("arpa",),H,0,64,g=.6); brillo(E["k2"]+.7); tema(T["c2"],E[4]-.1,["C","G"],("pizz","ritmo"),K,10,82); brillo(E["pop"]+.1); tierno(E["pop"]+.4,E[5]-.1,("C","F","G","C","F","G"),84)
    [tambor(E["k3"]+q,118) for q in(0,.65)]; misterio(E["k3"]+1.5,E["preg"]-.1,.9); suspenso()
def s27():
    misterio(0,T["b1"]-.1,.8); sube(T["b1"]-.3,T["b1"]+.2,60); tierno(T["b1"]+.2,E[2]-.1,("C","F","G","C"),86); tema(E[2],T["b5"]-.1,["F","C","G"],A,H,g=.9); misterio(T["b5"],T["b6"]-.1,.6); tema(T["b6"],E[3]-.1,["C","G"],("pizz","ritmo"),K,10,80); tema(E[3],E["sal"]-.1,["Am","F"],("arpa","cuer"),Q,0,66,g=.8); brillo(T["b8"]+.6); tierno(E["sal"]+.5,E[4]-.1,("F","C","Dm","G"),76); brillo(T["d0"]); sec(E["osc"],E["preg"]-.1,["Am","Dm","F"],("cuer","tromp"),1.0); mel(8,E["osc"],.4,[(33,2),(33,2),(38,2),(38,2),(41,2)],98); [tambor(E["ate"]+q,118) for q in(0,.5)]; suspenso()
def s28():
    misterio(0,E["cta"]-.1,.9); [tambor(E["cta"]+q,70+12*i) for i,q in enumerate((0,.5,1.0))]; sube(E["cta"],E["ver"],50); tambor(E["ver"],118); sec(E["ver"]+.2,T["c1"]-.1,["Am","F"],("cuer","tromp"),.9); tema(T["c1"],E[3]-.1,["Dm","G"],("pizz",),K,5,70,g=.7); tema(E[3],E[4]-.1,["Am","F","Dm","G"],("cuer","arpa"),[(76,2),(74,2),(72,2),(71,2),(69,4)],4,60,g=.8); toc2(E["m1"]); tema(T["b8"],E["k1"]-.1,["F","G"],("arpa","pizz"),H,0,70,g=.8); toc2(E["m2"]); brillo(E["m2"]+.7); tierno(T["d1"],E[5]-.1,("F","G"),78); tierno(E[5],E["preg"]-.1,("C","F"),80); suspenso()
def toc2(t):
    for q in(0,.38): tambor(t+q,112); n(3,t+q,36,.2,96)
def s29():
    tema(0,T["d0"]-.1,["Am","F"],("cuer","arpa"),Q,4,62,g=.8); sube(T["d0"],T["m0"],55); tierno(T["m0"],E[2]-.1,("F","G"),82); carrera(E["vue"]-.1,E["abr"]-.05); brillo(E["abr"]); tambor(E["abr"],90); tema(E["abr"]+.2,E[3]-.1,["C","G","Am","F","C","F","G"],("cuer","tromp","arpa"),H,4,92); tierno(E[3],E[4]-.1,("F","C","Dm","G","C","F"),74); tierno(E[4],T["b7"]-.3,("C","G"),80); tema(T["b7"]-.1,E["preg"]-.1,["Am","F","Dm","G"],("cuer","arpa"),[(76,2),(74,2),(72,2),(71,2),(69,4)],4,60,g=.7); suspenso()
def s30():
    tema(0,T["m0"]-.1,["Am","F","G"],("cuer","arpa"),Q,4,62,g=.8); brillo(T["m0"]); tierno(T["m0"]+.2,E[2]-.1,("C","F","G","C"),86); tema(E[2],E[3]-.1,["C","G","Am","F","C","G"],("cuer","tromp","arpa","ritmo"),H,4,96); tema(E[3],T["b7"]-.1,["C","F","G"],("tromp","cuer","ritmo"),H,7,88); sube(T["b7"],E["bai"],60)
    b=1/2.1; i=0; w=E["bai"]; f=E[5]-.6                        # fiesta al compas del baile
    while w+i*b<f:
        t=w+i*b; a=AC[["C","F","G","C"][(i//4)%4]]; n(8,t,a[0]-(12 if a[0]>47 else 0),.3,96); n(9,t,36,.1,96); n(9,t+b/2,42,.05,70); n(9,t+b/2,82,.05,60)
        if i%2: n(9,t,39,.1,88)
        for k in a[1:]: n(3,t+b/2,k,.15,76)
        i+=1
    J=[(72,.5),(76,.5),(79,1),(77,.5),(81,.5),(84,1),(83,.5),(79,.5),(74,1),(76,.5),(74,.5),(72,1)]; mel(10,w,b,J*int((f-w)/(b*8)),96); mel(4,T["b9"],b,J,70); calla(f,E["mov"]); brillo(f+.02); misterio(E["mov"],E["hue"]-.1,.9); brillo(E["hue"]+.2); tierno(E["hue"]+.4,E["preg"]-.1,("F","G"),82); suspenso()
M.update({k:k+"()" for k in("s%02d"%i for i in range(1,31))})
