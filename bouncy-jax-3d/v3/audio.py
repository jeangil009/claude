import numpy as np,wave
exec(open("tiempos.py").read()); SR=44100
from scipy.signal import butter,sosfilt,resample_poly
n=int(SR*DUR); voz=np.zeros((n,2)); fx=np.zeros((n,2)); r=np.random.default_rng(4)
for k,t in T.items():
    v,s=ON[k]; v=resample_poly(v,SR//300,s//300); v=v/np.sqrt(np.mean(v[abs(v)>.02]**2))*.17; i=int(t*SR); v=v[:n-i]; pa={"b":-.08,"s":.12,"c":.18}[k[0]]; voz[i:i+len(v)]+=np.outer(v,[1-pa,1+pa])*{"b":1,"s":.95,"c":.85}[k[0]]
def pon(t,x,a,pan=0): 
    i=int(t*SR); x=x[:n-i]; fx[i:i+len(x)]+=a*np.outer(x,[1-pan,1+pan])
def bar(f0,f1,l,vib=0): x=np.arange(int(l*SR))/SR; f=f0*(f1/f0)**(x/l)*(1+vib*np.sin(2*np.pi*7*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x*80)*np.minimum(1,(l-x)*20)
def rui(l,lo,hi,dec,at=400): x=np.arange(int(l*SR))/SR; return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=len(x)))*np.exp(-dec*x)*np.minimum(1,x*at)
def boing(l=.45,f=160): x=np.arange(int(l*SR))/SR; return np.sin(2*np.pi*(f*x+18*np.exp(-6*x)*np.sin(2*np.pi*13*x)/13*3))*np.exp(-6*x)
pon(.7,rui(2.3,1500,5000,.3,3),.05,-.4); ca=E["cae"]
for i in range(12): pon(ca+i*.07,bar(3200-120*i,2600-120*i,.09),.05,.3)
pon(ca+.95,boing(.4,230),.30,.3); pon(ca+1.45,boing(.3,280),.16,.3); s=E["salto"]
pon(s,bar(260,820,.35),.16); pon(s+1.13,rui(.35,60,600,12),1.0); pon(s+1.13,boing(.5,130),.32); p=E["pum"]
pon(p-.55,bar(300,700,.3),.10,.3); pon(p,rui(.3,60,900,13),1.0); pon(p+.02,boing(.6,150),.36); pon(p+.1,bar(420,1500,.75,.01),.13); pon(p+.85,bar(1500,520,.65,.01),.13,.3); pon(E["arb"],rui(.7,600,5200,6),.75,.4); pon(E["arb"]+.55,bar(420,900,.2),.13,.4)
q=E["nube"]
for i in range(9): pon(q+.25+i*.25,(rui(.08,1200,5000,50) if i%2 else rui(.12,250,1500,30)),.8 if i%2 else 1.0,(-1)**i*.35)
pon(q+2.4,rui(.6,300,3500,6),.6); pon(q+2.45,bar(700,1500,.18),.12); w=T["b10"]
z=E["des"]; pon(w,rui(z-w,50,260,0,2)*np.linspace(.15,.8,int((z-w)*SR)),.55); x=rui(E[7]-z+1.0,50,900,.35,30); pon(z,x*np.minimum(1,np.linspace(5,0,len(x))),.85); pon(z,bar(200,1300,1.6),.07,.2)
m0=T["s2"]; pon(m0+.1,bar(900,2300,.9,.01),.07,.3)
for i in range(16): pon(E["abr"]+i*.07,bar(r.uniform(2000,3800),r.uniform(2200,4000),.12),.035,r.uniform(-.6,.6))
for i in range(6): pon(E[9]+1.85+i*.08,bar(2400+200*i,2500+200*i,.14),.035,.4)
f=wave.open("m.wav"); z_=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,2)/32768; z_=np.pad(z_,((0,max(0,n-len(z_))),(0,0)))[:n]; hp=butter(2,45,"high",fs=SR,output="sos"); z_=sosfilt(hp,z_,axis=0); z_=z_/np.sqrt(np.mean(z_**2))*.085
e=np.convolve(abs(voz).mean(1),np.ones(9000)/9000,"same"); du=(1-.42*np.minimum(1,e*14))[:,None]; mix=voz+z_*du+fx*.62; g=int(.8*SR); mix[-g:]*=np.linspace(1,0,g)[:,None]; mix=np.tanh(mix*1.15)*.85
f=wave.open("a.wav","w"); f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR); f.writeframes((mix*32767).astype(np.int16).tobytes()); f.close()
rm=lambda x:round(float(np.sqrt(np.mean(x**2))),3); print("DUR",round(DUR,2),"voz",rm(voz[abs(voz[:,0])>.01]),"musica",rm(z_),"pico",round(float(abs(mix).max()),2)); print("musica por escena",[rm(z_[int(E[i]*SR):int((E[i+1] if i<9 else DUR)*SR)]) for i in range(1,10)])
