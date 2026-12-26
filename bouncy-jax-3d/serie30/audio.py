import numpy as np,wave,sys; CAP=sys.argv[1]
exec(open("tiempos.py").read()); SR=44100
from scipy.signal import butter,sosfilt,resample_poly
n=int(SR*DUR); voz=np.zeros((n,2)); fx=np.zeros((n,2)); r=np.random.default_rng(4)
for k,t in T.items():
    v,s=ON[k]; v=resample_poly(v,SR//300,s//300); v=v/np.sqrt(np.mean(v[abs(v)>.02]**2))*.17; i=int(t*SR); v=v[:n-i]; pa={"b":-.08,"n":.05,"c":.18,"d":.05,"o":.15,"m":.15}[k[0]]; voz[i:i+len(v)]+=np.outer(v,[1-pa,1+pa])*{"b":1,"n":.9,"c":.9,"d":.9,"o":1,"m":1}[k[0]]
def pon(t,x,a,pan=0): 
    i=int(t*SR); x=x[:n-i]; fx[i:i+len(x)]+=a*np.outer(x,[1-pan,1+pan])
def bar(f0,f1,l,vib=0): x=np.arange(int(l*SR))/SR; f=f0*(f1/f0)**(x/l)*(1+vib*np.sin(2*np.pi*7*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x*80)*np.minimum(1,(l-x)*20)
def rui(l,lo,hi,dec,at=400): x=np.arange(int(l*SR))/SR; return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=len(x)))*np.exp(-dec*x)*np.minimum(1,x*at)
def boing(l=.45,f=160): x=np.arange(int(l*SR))/SR; return np.sin(2*np.pi*(f*x+18*np.exp(-6*x)*np.sin(2*np.pi*13*x)/13*3))*np.exp(-6*x)
def glu(f): x=np.arange(int(.13*SR))/SR; return np.sin(2*np.pi*(f*x+f*2.2*x*x))*np.exp(-18*x)*np.minimum(1,x*200)
def pedo(l): x=np.arange(int(l*SR))/SR; f=150+70*np.sin(2*np.pi*1.3*x)+60*np.exp(-x)+25*np.sin(2*np.pi*9*x); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); y=s*.5+r.normal(size=len(x))*.35; return sosfilt(butter(2,[180,1900],"band",fs=SR,output="sos"),y)*np.minimum(1,x*40)*np.minimum(1,(l-x)*6)

def soplo(a,b,f=260): 
    k=a
    while k<b-.1: l=min(.45,b-k); pon(k,rui(l,1200,5000,.6,8),.13); pon(k,bar(f+(k-a)*60,f*1.35+(k-a)*80,l),.09); k+=.62
def plop(t,g=1.0): pon(t,rui(.10,300,6000,45),.8*g); pon(t,bar(900,180,.12),.28*g)
def bote(t,g=1.0,pan=0): pon(t,bar(230,120,.16),.42*g,pan); pon(t,rui(.08,200,1600,50),.30*g,pan)
def cae(t): pon(t,rui(.4,50,700,10),1.0); pon(t,boing(.55,120),.34)
def pasos(a,b,p=.3,pan=0): 
    for k in np.arange(a,b,p): pon(k,rui(.07,250,2200,45),.26,pan)
def patin(a,b): pon(a,rui(b-a,1500,5000,.3,3),.05,-.3); pon(b-.05,rui(.22,900,4000,14),.22,-.1)
def salto_(t,pan=0,g=.12): pon(t,bar(380,900,.22),g,pan)
def morder(t,g=.7,pan=.1): pon(t,rui(.12,900,7000,30),g,pan); pon(t+.05,rui(.10,400,3000,40),g,pan)
def bril(t): 
    for i in range(12): pon(t+i*.05,bar(r.uniform(2000,3800),r.uniform(2200,4000),.12),.026,r.uniform(-.6,.6))
def grillo(a,b):
    for k in np.arange(a,b,1.15): pon(k,np.tile(bar(4200,4250,.035)*1.0,4)*1,.012,.6)
def lluv(a,b,g=.16): pon(a,rui(b-a,1800,8000,.0,2)*np.minimum(1,((b-a)-np.arange(int((b-a)*SR))/SR)*3),g)
FX=dict(
chicle="""patin(.3,1.8); soplo(E["s1"],E["p1"]); plop(E["p1"],.6); soplo(E["s2"],E["p2"],220); plop(E["p2"],.9); soplo(E["s3"],E["sube"],180); pon(E["sube"],bar(220,620,1.2,.02),.10); pasos(T["b7"],E["agarra"]-.35,.2,.2); salto_(E["agarra"]-.35,.1); pon(E["agarra"],bar(500,420,.5,.05),.07); plop(E["p3"],1.4); pon(E["p3"]+.1,bar(1300,300,.65),.12); cae(E["cae"]); pon(E["cae"]+.06,rui(.5,200,1500,9),.5)
for i in range(3): pon(T["b8"]+i*1.0,bar(180,420,.5,.08),.08)
soplo(E["s4"],E["vuela"],330); pon(E["vuela"],bar(330,900,1.8,.03),.09,.2)""",
zanahoria="""pasos(.5,E["mira"],.312,.2); patin(E["entra"],3.2); morder(E["muerde"]); morder(E["ma"])
for k in np.arange(E["ma"]+.3,T["b1"]-.2,.31): morder(k,.16,.2)
salto_(T["b1"]-.05,-.1); bril(E[3]+.1); plop(E[3]+.15,.5); pasos(E["sigue"],E["llega"],.33,-.1); pon(E["llega"],rui(1.0,900,5000,.5,4),.10,.3); pon(E["salta"],rui(.45,700,5000,7),.6,.3); salto_(E["salta"],.3); pon(E["hip"],bar(420,900,.13),.16,.2); pon(E["hip"]+.36,boing(.3,240),.2,.2)
for k in np.arange(E["come"],E["ultimo"],.26): morder(k,.30,(-1)**int(k*4)*.2)
bril(E["ultimo"]+.2)""",
nube="""patin(.3,1.8); pon(E["nub"],bar(300,190,1.0,.02),.08,.3); lluv(E["llu"],E[2],.15); pon(E["llu"],rui(.9,45,220,3),.8); lluv(E[2],E["si"],.05); patin(E["h1"],E["h1"]+1.0); patin(E["h1"]+1.2,E["h1"]+2.2); bril(E["si"]); pon(E["si"],bar(400,1200,.4),.10); bril(E["arc"]+.6); salto_(E["jue"]+.3,.2)
for k in np.arange(E["jue"]+.8,E["gota"]-.1,1/1.35): pon(k,boing(.4,230),.20,.05)
pon(E["gota"],glu(700),.4,-.1); pon(E["gota"]+.02,rui(.2,900,6000,14),.35,-.1)""",
escondidas="""patin(.3,1.7); patin(E["corre"],E["corre"]+1.5); pon(E[2],rui(.7,900,5000,3,6),.28,-.3); pasos(T["c1"]+.2,E["pasa"]+.9,.21,.1); pasos(E["pasa"]+1.3,T["c2"]-.3,.21,-.1); pon(E["sale"],rui(.5,700,5000,7),.65,-.3); salto_(E["sale"],-.2,.15); salto_(E["trepa"],0,.15); pon(E["trepa"]+.55,boing(.35,260),.24); pon(T["b5"]+.3,rui(.9,900,5000,2,6),.3,-.3); patin(E["arbol"],E["arbol"]+1.1); pon(T["c6"],bar(300,900,.25),.14); pon(T["c6"]+.1,boing(.4,240),.2); bril(E["risa"])""",
pelota="""patin(.3,1.7)
for i in range(12):
    k=E["bota"]+(i+.5)/1.7
    if k<E["esc"]: bote(k,.9,-.1)
pon(E["esc"],bar(260,900,.35),.14); bote(E["esc"],1.1); bote(E["esc"]+.8,.9,.2); bote(E["esc"]+1.7,.6,.6); bote(E["n1"]-.55,.8,-.1); bote(E["n1"]+.15,.9,.2); salto_(E["n1"]-.2,.1); bote(E["n2"],.9,-.1); salto_(E["n2"]-.45); pasos(E[2],E["n1"]-.2,.21); bote(E["cab"],1.2,.1); pon(E["cab"],boing(.4,300),.26,.1); bote(E["cab"]+.95,.7,.5); pon(E[3]+.3,bar(1300,380,max(.5,E["nar"]-E[3]-.3),.01),.07); bote(E["nar"],1.4); pon(E["nar"],boing(.5,200),.34); cae(E["nar"]+.55); bote(E["nar"]+.75,.7,.2); bote(E["nar"]+1.35,.5,.3); salto_(E["sube"],.1); pon(E["sube"]+.5,boing(.3,260),.18); bote(E["cae"],.9); bril(E["cae"]+.1); bote(E["bonk"],1.1); pon(E["bonk"],boing(.35,320),.26); bote(E["bonk2"],1.2); pon(E["bonk2"],boing(.4,200),.3); bote(E["bonk2"]+.65,.7,.2); bote(E["bonk2"]+1.2,.4,.3)""",
noche="""grillo(.8,DUR-2)
for k in("b2","b3","b4"): bril(T[k]+.15)
salto_(T["c1"]-.05,.2,.08); salto_(T["c2"]-.05,.2,.08); pon(E["agua"],bar(900,1300,.2),.05)
for i in range(6): pon(E["bebe"]+.1+i*.19,glu(330+20*i),.22,.2)
bril(E["abz"]+.6)
for k in np.arange(E["dor"]+.9,DUR-1.5,2.4): pon(k,rui(1.0,150,700,1.2,3)*(1+.6*np.sin(2*np.pi*24*np.arange(int(1.0*SR))/SR)),.16,-.2); pon(k+1.15,bar(620,480,.6),.018,-.2)
pon(E["tapa"]+.1,rui(.5,500,2500,5,8),.22); pon(E["dor2"]+.5,bar(2400,1200,1.0),.03,.2)""")
exec(open("audio_serie.py").read()); exec(FX[CAP])
f=wave.open(f"m_{CAP}.wav"); z_=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,2)/32768; z_=np.pad(z_,((0,max(0,n-len(z_))),(0,0)))[:n]; hp=butter(2,45,"high",fs=SR,output="sos"); z_=sosfilt(hp,z_,axis=0); z_=z_/np.sqrt(np.mean(z_**2))*(.060 if CAP in ('noche','s04','s08') else .080)
e=np.convolve(abs(voz).mean(1),np.ones(9000)/9000,"same"); du=(1-.42*np.minimum(1,e*14))[:,None]; mix=voz+z_*du+fx*.62; g=int(.8*SR); mix[-g:]*=np.linspace(1,0,g)[:,None]; mix=np.tanh(mix*1.15)*.85
f=wave.open(f"a_{CAP}.wav","w"); f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR); f.writeframes((mix*32767).astype(np.int16).tobytes()); f.close()
rm=lambda x:round(float(np.sqrt(np.mean(x**2))),3); print(CAP,"DUR",round(DUR,2),"voz",rm(voz[abs(voz[:,0])>.01]),"musica",rm(z_),"pico",round(float(abs(mix).max()),2))
