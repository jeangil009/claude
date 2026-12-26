import mido,subprocess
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
# 1 paseo
b=sec(0,T["bh1"],["C","G","F","G"],("pizz","ritmo")); mel(10,0,b,J1+[(69,.5),(72,.5),(77,1),(76,1),(72,1),(74,1),(79,1),(74,2)],80); calla(T["bh1"]-.02,9e9); golpe(T["bh1"])
b=sec(T["c0"],T["bh2"],["Am","Dm","G"],("pizz",),.75); mel(5,T["c0"],b,[(69,1),(68,1),(69,2),(0,4),(71,1),(70,1),(71,2)],62); calla(T["bh2"]-.02,9e9); golpe(T["bh2"],62)
# 2 agua
b=sec(E[2],E["beb"],["F","C"],("pizz","arpa"),.85); 
for i in range(10): n(5,E["beb"]+.1+i*.2,(48,52)[i%2]+i//2,.12,70); n(3,E["beb"]+.1+i*.2,60+i,.1,60)
mel(10,T["b2"]-.05,.12,[(72,1),(76,1),(79,1),(84,2)],84); golpe(T["bh3"],64)
mel(6,E["moja"]+.75,.32,[(58,1),(57,1),(56,1),(55,3)],72); b=sec(T["b3"]-.1,E[3],["F","G"],("pizz","arpa"),.8)
# 3 globo: sube la escala y luego carrera
b=sec(E[3],E["inf"],["C","G"],("pizz","ritmo"),.9)
for i in range(15): n(3,E["inf"]+i*.195,55+i,.14,58+2*i); n(2,E["inf"]+i*.195,43+i,.2,40+2*i)
for i in range(12): n(9,E["inf"]+2.1+i*.07,38,.03,20+3*i)
v=E["vue"]; w=E["cae"]; q=(w-v)/16; n(1,T["bh5"],84,.2,84)
for i in range(16): k=(72,76,79,76,74,77,81,77,79,83,86,83,84,79,76,72)[i]; n(10,v+i*q,k,q*.8,92); n(1,v+i*q,k+12,q*.6,66); n(3,v+i*q,(48,55)[i%2],q*.5,84); n(9,v+i*q,(76,77)[i%2],.05,70)
n(9,w,41,.4,112); n(9,w,57,1,60); mel(5,w+.35,.22,[(60,1),(59,1),(58,1),(57,3)],78); mel(0,w+.6,.18,[(84,1),(88,1),(84,1),(88,1),(84,1),(88,1),(84,1),(88,2)],50)
# 4 fantasma
mel(7,T["c3"]-.05,.09,[(84,1),(88,1),(91,1),(96,3)],80); mel(10,E["va"],.09,[(72,1),(74,1),(76,1),(77,1),(79,1),(81,1),(83,1),(84,1),(86,1)],78)
b=sec(E["fan"],E["lleg"],["Am"],("pizz",),.8); mel(5,E["fan"],b,[(57,.5),(0,.5),(60,.5),(0,.5),(59,.5),(0,.5),(56,1)],82)
for k in(56,59,62,65): n(2,T["c4"],k,.7,82)
n(9,T["c4"],49,.8,58); b=sec(T["b5"]-.2,T["bh4"],["F","G"],("cuer","arpa"),.8); mel(4,T["b5"]-.2,b,[(69,1),(72,1),(77,2),(76,1),(74,1),(79,2)],70); golpe(T["bh4"],65)
for i in range(12): n(1,T["bh4"]+.12+i*.06,72+(0,4,7,12)[i%4]+i,.2,64)
n(9,E["sab"],41,.3,90)
b=sec(T["c5"],E[5],["C","F","G","C"],("pizz","ritmo palmas","ritmo","tromp"),.9); mel(10,T["c5"],b,[(72,.5),(72,.5),(76,.5),(72,.5),(79,1),(76,1),(77,.5),(77,.5),(81,.5),(77,.5),(84,1),(81,1),(79,.5),(81,.5),(83,.5),(86,.5),(83,1),(79,1),(84,2)],72)
# 5 celebracion y remate
f=E["fie"]; b=sec(E[5],f,["F","G"],("pizz","arpa"),.8); b=sec(f,T["ch1"],["C"],("pizz","ritmo palmas","tromp","timb"),1.1); mel(10,f,b,[(79,.5),(81,.5),(83,.5),(84,.5),(88,1),(84,1)],94)
calla(T["ch1"]-.02,9e9); golpe(T["ch1"],67); b=sec(T["b8"]-.05,T["ch2"],["Dm","G"],("pizz",),.7); golpe(T["ch2"],69); z0=T["c7"]; calla(z0-.02,9e9)
b=sec(z0,DUR-1.0,["C","G"],("pizz","ritmo palmas","tromp","ritmo"),1); mel(10,z0,b,[(79,.5),(76,.5),(79,.5),(76,.5),(84,1),(81,1),(79,.5),(81,.5),(83,.5),(86,.5),(83,2)],92)
for i,k in enumerate((48,60,64,67,72,76,84)): n(1,DUR-1.0+i*.03,k,.8,78); n(6,DUR-1.0,k,.5,60)
n(9,DUR-1.0,49,.8,70)
ev.sort(key=lambda e:e[0]); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=500000))
for c,k in P.items(): tr.append(mido.Message("program_change",channel=c,program=k))
PAN={0:80,1:40,2:64,3:50,4:76,5:52,6:44,7:88,8:64,10:74}
for c in V: tr.append(mido.Message("control_change",channel=c,control=7,value=V[c])); tr.append(mido.Message("control_change",channel=c,control=91,value=62)); tr.append(mido.Message("control_change",channel=c,control=10,value=PAN.get(c,64)))
u=0
for t,e in ev: k=int(t*1000); tr.append(e.copy(time=max(0,k-u))); u=max(u,k)
m.save("m.mid"); subprocess.run("fluidsynth -ni -g 0.6 -r 44100 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid",shell=True,capture_output=True); print("notas",len(ev)//2)
