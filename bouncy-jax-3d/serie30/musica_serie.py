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
M.update({k:k+"()" for k in("s01","s02","s03","s04","s05")})
