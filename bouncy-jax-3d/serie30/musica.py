import mido,subprocess,sys; CAP=sys.argv[1]
exec(open("tiempos.py").read())
m=mido.MidiFile(ticks_per_beat=500); ev=[]
P={0:8,1:46,2:48,3:45,4:73,5:71,6:60,7:9,8:32,10:12}; V={0:92,1:78,2:58,3:82,4:78,5:80,6:56,7:58,8:80,10:84,9:58}
def n(c,t,k,l,v=80): ev.append((t,mido.Message("note_on",channel=c,note=int(k),velocity=max(1,min(127,int(v)))))); ev.append((t+l,mido.Message("note_off",channel=c,note=int(k))))
AC=dict(C=(48,60,64,67),Am=(45,60,64,69),F=(41,60,65,69),G=(43,59,62,67),Dm=(50,62,65,69),Em=(40,59,64,67),D=(50,62,66,69),A=(45,61,64,69),Bb=(46,58,62,65))
TEMA=[(67,1),(72,1),(76,1.5),(74,.5),(72,1),(69,1),(67,2),(69,1),(72,1),(77,1.5),(76,.5),(74,3),(0,1)]
TEM2=[(67,1),(72,1),(79,1.5),(77,.5),(76,1),(72,1),(69,2),(74,1),(76,1),(77,1),(71,1),(72,4)]
def mel(c,t,b,s,v=90,o=0,leg=.95):
    for k,q in s:
        if k: n(c,t,k+o,b*q*leg,v)
        t+=b*q
def sec(t0,t1,ac,est,v=1.0):
    b=(t1-t0)/(4*len(ac))
    for i,a in enumerate(ac):
        a=AC[a]; t=t0+4*b*i; up=a[1:]
        if "arpa" in est:
            for q in range(8): n(1,t+q*b/2,(up+(up[0]+12,up[1]+12,up[0]+12,up[2],up[1]))[q],b*1.2,62*v)
        if "cuer" in est:
            for k in up: n(2,t,k,4*b,64*v)
            n(2,t,a[0],4*b,58*v)
        if "pizz" in est:
            for q in range(4): n(3,t+q*b,(a[0]+12 if q%2==0 else up[1]),b*.4,84*v); n(3,t+(q+.5)*b,up[2 if q%2 else 0],b*.3,60*v)
            n(8,t,a[0]-(12 if a[0]>47 else 0),b*.8,72*v); n(8,t+2*b,a[0]-(12 if a[0]>47 else 0)+7,b*.8,64*v)
        if "ritmo" in est:
            for q in range(4): n(9,t+(q+.5)*b,82,.05,54*v); (n(9,t+q*b,39 if est.count("palmas") else 76,.05,56*v) if q%2 else n(9,t+q*b,77,.05,44*v))
        if "tromp" in est: 
            for k in up: n(6,t,k,3.8*b,66*v)
        if "timb" in est:
            for q in(0,1.5,2,3.5): n(9,t+q*b,41,.2,70*v)
        if "cel" in est:
            for q in range(8): n(0,t+q*b/2,up[(q*2)%3]+12+(12 if q%4==3 else 0),b*.6,46*v)
    return b
J1=[(67,.5),(69,.5),(72,1),(76,1),(72,1),(74,.5),(76,.5),(74,1),(71,1),(67,1)]
J2=[(72,.5),(74,.5),(77,1),(81,1),(77,1),(79,.5),(77,.5),(74,1),(71,1),(72,1)]
def golpe(t,k=60,v=84):                                       # "¡hip!": la musica se corta y contesta el fagot
    n(1,t,k+24,.25,v); n(8,t,k-12,.2,90); n(5,t+.62,k+3,.14,74); n(5,t+.80,k,.30,74)
def calla(a,b):                                               # borra notas que empiezan en ese hueco (salvo percusion)
    global ev
    ev=[e for e in ev if not (a<=e[0]<b and e[1].type=="note_on" and e[1].velocity>0)]
P[11]=22; V[11]=70

A=("pizz","ritmo"); BB=("pizz","ritmo palmas","ritmo","tromp"); S_=("cuer","arpa")
def sube(a,b,k=55,s=1): 
    q=int((b-a)/.16)
    for i in range(q): n(3,a+i*.16,k+i*s,.12,56+2*i); n(2,a+i*.16,k-12+i*s,.18,42+2*i)
def baja(t,k=84,q=10,p=.06):
    for i in range(q): n(1,t+i*p,k-2*i,.2,70)
def brillo(t,k=84): mel(7,t,.08,[(k,1),(k+4,1),(k+7,1),(k+12,3)],80)
def triste(t): mel(5,t,.30,[(58,1),(57,1),(56,1),(55,3)],76)
def tambor(t,v=108): n(9,t,41,.4,v); n(9,t,57,1,v*.55)
def cierre(): 
    f=DUR-1.0; calla(f-.02,9e9)
    for i,k in enumerate((48,60,64,67,72,76,84)): n(1,f+i*.03,k,.8,78); n(6,f,k,.5,60)
    n(9,f,49,.8,66)
def tema(a,b,ac,est,J,c=10,v=80,o=0,g=1.0): 
    q=sec(a,b,ac,est,g); L=4*len(ac); t=a; i=0; z=[]
    while sum(x[1] for x in z)<L: z.append(J[i%len(J)]); i+=1
    mel(c,a,q,z,v,o); calla(b-.01,b+.0)

M={}
M['chicle']='K=[(72,.5),(72,.5),(76,.5),(79,.5),(81,1),(79,1),(77,.5),(76,.5),(74,.5),(77,.5),(76,1),(72,1)]\ntema(0,E["s1"],["C","F","G","C"],A,K); sube(E["s1"],E["p1"]-.1,60); tambor(E["p1"],60); tema(E["p1"]+.35,E["s2"],["F","G"],A,K[4:],o=0); sube(E["s2"],E["p2"]-.1,52); tambor(E["p2"],90); tema(E["p2"]+.5,E["s3"],["Am","F","G"],A,K[2:]); sube(E["s3"],E["sube"],45)\ntema(E["sube"],E["p3"],["F","C","Dm","G"],("cuer","arpa","cel"),[(77,2),(81,2),(84,3),(83,1),(81,2),(79,2),(77,2),(79,2)],4,82); baja(E["p3"]+.05); tambor(E["cae"]); triste(E["cae"]+.5); q=tema(T["c3"],E["s4"],["C","F","G","C"],BB,K,v=88); sube(E["s4"],E["vuela"],50)\ntema(E["vuela"],DUR-1,["F","G","C","C"],("cuer","arpa","ritmo palmas","ritmo","pizz"),[(77,1),(79,1),(81,1),(84,1),(83,1),(81,1),(79,2),(76,.5),(79,.5),(84,1),(88,2)],10,88)'
M['zanahoria']='K=[(67,1),(64,.5),(67,.5),(72,1),(71,.5),(69,.5),(67,1),(69,1),(71,1),(74,1)]\ntema(0,E["mira"],["C","Am","F","G"],A,K); D=[(57,.5),(0,.5),(60,.5),(0,.5),(59,.5),(0,.5),(56,1)]; mel(5,E["mira"],.26,D+D[:3],76); \nfor q in (E["muerde"],E["ma"]): n(9,q,76,.1,90)\nb=E[2]; tambor(T["b1"],80); triste(T["b1"]+.5); sec(T["b2"],T["c1"],["Am","Dm"],("pizz",),.7); mel(5,T["c1"],.2,[(72,1),(71,1),(72,1),(71,1),(72,2)],64)\nJ_=[(57,1),(60,.5),(64,.5),(63,1.5),(0,.5),(62,1),(59,.5),(56,.5),(57,2)]; tema(E[3],E["llega"],["Am","Dm","Am","Em","Am","Dm"],("pizz","ritmo palmas"),J_,5,84); \nfor i in range(10): n(9,E["llega"]+.1+i*.1,38,.05,20+5*i)\ntambor(E["salta"],80); baja(E["salta"]+.05); tema(E[5],E["hip"]-.2,["F","G"],S_,[(69,2),(72,2),(71,2),(74,2)],4,66,g=.7); n(5,E["hip"]+.4,48,.4,70); tema(T["b8"],DUR-1,["C","F","G","C","F","G","C","C"],BB,K,v=88)'
M['nube']='K=[(76,1),(79,1),(84,1.5),(83,.5),(81,1),(79,1),(77,2)]\ntema(0,E["nub"],["C","F"],A,K); tema(E["nub"],E["llu"],["Dm"],("pizz",),[(62,1),(61,1),(62,2)],5,70); tambor(E["llu"],50); tema(E["llu"]+.2,E[2],["Dm","G","Am","Dm","G","C"],A,[(74,.5),(77,.5),(74,.5),(71,.5),(72,1),(69,1)],10,72,g=.9)\ntema(E[2],E["si"]-.1,["Am","F","Dm","G","Am","F","G"],S_,[(76,2),(72,2),(69,3),(0,1),(77,2),(74,2),(71,3),(0,1)],4,74,g=.75); brillo(E["si"]); tema(E["si"]+.4,E["arc"],["C","F","G"],("pizz","ritmo","arpa"),K,v=86); \nfor i in range(18): n(1,E["arc"]+i*.07,60+(0,2,4,7,9)[i%5]+12*(i//5),.3,72)\nn(9,E["arc"]+1.3,49,1,70); tema(E["arc"]+1.4,E["jue"],["C","G","F","G"],("cuer","tromp","arpa","timb"),K,10,90); tema(E["jue"],DUR-1,["C","F","G","C","F","G","C","C"],BB,[(q,l/2) for q,l in K],v=88)'
M['escondidas']='K=[(72,.5),(0,.5),(76,.5),(0,.5),(74,.5),(72,.5),(74,1),(71,.5),(0,.5),(74,.5),(0,.5),(72,1),(67,1)]\ntema(0,E["corre"],["C","G","C"],A,K); \nfor i in range(14): n(10,E["corre"]+i*.1,72+(i*5)%12,.08,72)\nD=[(57,.5),(0,.5),(60,.5),(0,.5),(59,.5),(0,.5),(56,1)]; tema(E[2],T["c2"],["Am","Dm","Am"],("pizz",),D,5,78,g=.8); brillo(E["sale"]); n(9,E["sale"],49,.6,60); tema(E["sale"]+.3,E["trepa"],["C","F","G"],BB,K,v=84); baja(E["trepa"],72,6,.05); mel(0,E["trepa"]+.6,.11,[(84,1),(88,1),(91,1),(96,2)],64)\ntema(E["trepa"]+1.1,E[5],["Am","Dm","G","Am","Dm","Em"],("pizz","ritmo palmas"),D,5,80,g=.85); \nfor i in range(6): n(9,T["c6"]-.65+i*.1,38,.05,30+9*i)\ntambor(T["c6"],80); brillo(T["c6"]+.05); tema(T["b9"]-.1,DUR-1,["F","G","C","C"],BB,K,v=90)'
M['pelota']='K=[(79,.5),(76,.5),(72,.5),(76,.5),(79,1),(84,1),(81,.5),(77,.5),(72,.5),(77,.5),(81,1),(79,1)]\ntema(0,E["esc"],["C","F","G","C"],A,K); baja(E["esc"],91,8,.05); tema(E["esc"]+.5,E[2],["Dm","G"],A,K[6:],v=76)\nQ=[(76,.25),(77,.25),(79,.5),(76,.5),(72,.5),(74,.25),(76,.25),(77,.5),(74,.5),(71,.5)]; tema(E[2],E[3],["C","G","C","F","G","C"],("pizz","ritmo palmas","ritmo"),[(a,b) for a,b in Q],10,88); tema(E[3],E["nar"],["F","G"],("cuer","pizz"),[(77,1),(81,1),(84,2),(83,1),(86,1),(88,2)],4,80); tambor(E["nar"],90); triste(E["nar"]+.6)\ntema(E[4],E["sube"],["F","G"],("pizz","arpa"),K,v=70); sube(E["sube"],E["cae"]-.05,48); n(9,E["cae"],49,.8,74); tema(E["cae"]+.05,E["bonk"],["C","F","G","C"],BB,K,v=92); mel(5,E["bonk2"]+.25,.13,[(60,1),(59,1),(60,2)],78); tema(E["bonk2"]+.7,DUR-1,["G","C"],BB,K,v=86)'
M['noche']='K=[(76,1),(79,2),(76,1),(72,2),(0,1),(74,1),(77,2),(74,1),(71,2),(0,1),(72,1),(76,2),(79,1),(84,2),(81,1),(79,2),(77,1),(76,3),(0,3)]\nV[10]=70; NA=("arpa","cuer"); tema(0,E[2],["C","Am","F","G"],NA,K,0,74,g=.8)\nfor i,k in enumerate(("b2","b3","b4")): brillo(T[k]+.15,79+i*2)\ntema(E[2],E[3],["F","C","G"],("arpa","cel"),[(69,2),(72,2),(76,2),(72,2),(71,2),(74,2)],4,60,g=.7); tema(E[3],E["abz"],["C","F","Dm","G"],("pizz","arpa"),K[7:],5,66,g=.75); tema(E["abz"],E[4],["F","G","C"],NA,[(77,2),(81,2),(79,2),(83,2),(84,3),(0,1)],4,74,g=.85); tema(E[4],E["dor"],["Am","G"],NA,[(69,3),(67,1),(71,4)],4,60,g=.7); mel(5,E["sorp"],.2,[(60,1),(64,1),(67,2)],58)\ntema(E["dor"],DUR-1.6,["C","Am","F","G","C","F","G","C"],("arpa",),K,0,62,g=.7)'
exec(open("musica_serie.py").read()); exec(M[CAP]); cierre()
ev.sort(key=lambda e:e[0]); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=500000))
for c,k in P.items(): tr.append(mido.Message("program_change",channel=c,program=k))
PAN={0:80,1:40,2:64,3:50,4:76,5:52,6:44,7:88,8:64,10:74}
for c in V: tr.append(mido.Message("control_change",channel=c,control=7,value=V[c])); tr.append(mido.Message("control_change",channel=c,control=91,value=62)); tr.append(mido.Message("control_change",channel=c,control=10,value=PAN.get(c,64)))
u=0
for t,e in ev: k=int(t*1000); tr.append(e.copy(time=max(0,k-u))); u=max(u,k)
m.save(f"m_{CAP}.mid"); subprocess.run(f"fluidsynth -ni -g 0.6 -r 44100 -F m_{CAP}.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m_{CAP}.mid",shell=True,capture_output=True); print("notas",len(ev)//2)
