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
# 1 noche tranquila -> caida
b=sec(0,E["cae"],["C","Am"],("arpa","cuer")); mel(0,0,b,TEMA[:7],88,12); mel(4,2*b*2,b,[(72,1),(69,1),(67,2)],62)
for i,k in enumerate(range(96,72,-1)): n(7,E["cae"]+i*.036,k,.08,70-i)
n(9,E["cae"]+.95,41,.3,80); mel(10,E["cae"]+.97,.25,[(60,1),(64,1),(67,1),(72,2)],80)
b=sec(E["cae"]+1.95,E[2],["F","G"],("pizz",),.8); mel(5,E["cae"]+1.95,b,[(69,1),(72,1),(69,1),(65,1),(67,1),(71,1),(74,2)],66)
# 2 triste y esperanza
q=T["b3"]-.1; b=sec(E[2],q,["Am","Em"],("cuer",),.85); mel(5,E[2],b,[(76,1.5),(74,.5),(72,2),(71,1.5),(69,.5),(71,2)],64); b=sec(q,E[3],["F","G"],("cuer","arpa")); mel(4,q,b,[(69,1),(72,1),(77,1.5),(76,.5),(74,1),(79,3)],74)
# 3 saltar
s=E["salto"]; b=sec(E[3],s,["C","C"],("pizz","ritmo")); mel(10,E[3],b,[(67,1),(67,1),(72,1),(0,1),(67,1),(69,1),(71,1),(72,1)],78)
for i,k in enumerate((60,64,67,72,76,79,84,88)): n(1,s+i*.06,k,.5,80)
n(9,s+1.13,41,.3,95); n(9,s+1.13,57,.8,42); mel(5,s+1.3,.2,[(67,1),(66,1),(65,1),(64,3)],74)
b=sec(s+1.95,E[4],["F","G"],("pizz",)); mel(10,s+1.95,b,[(72,.5),(74,.5),(76,1),(72,1),(0,1),(74,.5),(76,.5),(77,1),(79,2)],70)
# 4 sube y baja
p=E["pum"]; b=sec(E[4],p,["D","A"],("pizz","ritmo")); mel(10,E[4],b,[(69,1),(74,1),(78,1),(74,1),(76,1),(73,1),(76,1),(79,1)],78)
for i in range(18): n(9,p-.7+i*.039,38,.03,24+i*2)
n(9,p,41,.3,100); n(9,p,49,1,54)
for i,k in enumerate((62,66,69,74,78,81,86,90)): n(1,p+i*.07,k,.6,84)
for k in(62,66,69,74): n(2,p,k,1.45,76)
n(9,E["arb"],41,.3,84); mel(5,E["arb"]+.3,.22,[(62,1),(65,1),(62,2)],70)
b=sec(E["arb"]+1.3,E[5],["G"],("pizz",)); mel(10,E["arb"]+1.3,b,[(79,.5),(77,.5),(74,1),(71,1),(67,1)],74)
# 5 idea y construccion
mel(7,T["b8"]-.05,.09,[(84,1),(88,1),(91,1),(96,3)],84); b=sec(T["b8"]+.3,E["nube"],["C","F"],("pizz","arpa"),.8)
b=sec(E["nube"],E[6],["C","F","G","C"],("pizz","ritmo palmas","ritmo","tromp")); mel(10,E["nube"],b,[(72,.5),(72,.5),(76,.5),(72,.5),(79,1),(76,1),(77,.5),(77,.5),(81,.5),(77,.5),(84,1),(81,1),(79,.5),(81,.5),(83,.5),(86,.5),(83,1),(79,1),(84,2),(0,2)],92); mel(4,E["nube"],b,[(84,2),(79,2),(81,2),(77,2),(83,2),(79,2),(84,3)],66)
# 6 despegue
w=T["b10"]; b=sec(E[6],w,["F","G"],("cuer","pizz")); 
for i in range(3): n(2,w+i*.6,55+i*2,.6,66); n(2,w+i*.6,43+i*2,.6,66); n(9,w+i*.6,41,.3,70+8*i)
for i in range(14): n(9,E["des"]-.55+i*.04,38,.03,22+3*i)
z=E["des"]; n(9,z,49,2,74); n(9,z,41,.4,105); b=sec(z,E[7],["C","F","G","C"],("cuer","tromp","timb","arpa"),1.15); mel(4,z,b,[(67,.5),(72,.5),(76,1.5),(74,.5),(72,1),(69,.5),(72,.5),(77,1.5),(76,.5),(77,1),(79,1),(83,1),(86,1),(83,1),(84,4)],96,0); mel(6,z,b,[(67,.5),(72,.5),(76,1.5),(74,.5),(72,1),(69,.5),(72,.5),(77,1.5),(76,.5),(77,1),(79,1),(83,1),(86,1),(83,1),(84,4)],80,-12)
# 7 espacio y luna
b=sec(E[7],E[8],["C","Am","F","G"],("cuer","cel","arpa")); mel(0,E[7],b,TEMA,86,12); mel(5,E[7]+8*b,b,[(69,1),(72,1),(77,1.5),(76,.5),(74,3)],60)
# 8 familia
a=E["abr"]; b=sec(E[8],a,["F","G"],("cuer","arpa")); mel(4,E[8],b,[(69,1),(72,1),(77,2),(74,1),(79,1),(83,2)],74)
n(9,a,49,2,48); n(7,a,96,1.5,70); b=sec(a,E[9],["C","Am","F","G"],("cuer","arpa","tromp","cel"),1.05); mel(4,a,b,TEM2[:7]+[(77,1),(76,1),(74,1),(72,1),(74,3)],88); mel(0,a,b,TEM2[:7]+[(77,1),(76,1),(74,1),(72,1),(74,3)],72,12)
# 9 buenas noches
b=sec(E[9],DUR-1.4,["C","F","G"],("cuer","arpa"),.8); mel(0,E[9],b,[(67,1),(72,1),(76,2),(77,1),(76,1),(72,2),(74,1),(76,1),(74,1),(71,1)],82,12)
for i,k in enumerate((48,60,64,67,72,76,84)): n(1,DUR-1.4+i*.05,k,1.3,70); n(2,DUR-1.4,k,1.3,46)
n(7,DUR-1.0,96,.9,60)
ev.sort(key=lambda e:e[0]); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=500000))
for c,k in P.items(): tr.append(mido.Message("program_change",channel=c,program=k))
PAN={0:80,1:40,2:64,3:50,4:76,5:52,6:44,7:88,8:64,10:74}
for c in V: tr.append(mido.Message("control_change",channel=c,control=7,value=V[c])); tr.append(mido.Message("control_change",channel=c,control=91,value=62)); tr.append(mido.Message("control_change",channel=c,control=10,value=PAN.get(c,64)))
u=0
for t,e in ev: k=int(t*1000); tr.append(e.copy(time=max(0,k-u))); u=max(u,k)
m.save("m.mid"); subprocess.run("fluidsynth -ni -g 0.6 -r 44100 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid",shell=True,capture_output=True); print("notas",len(ev)//2)
