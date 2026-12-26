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
def glu(f): x=np.arange(int(.13*SR))/SR; return np.sin(2*np.pi*(f*x+f*2.2*x*x))*np.exp(-18*x)*np.minimum(1,x*200)
def pedo(l): x=np.arange(int(l*SR))/SR; f=150+70*np.sin(2*np.pi*1.3*x)+60*np.exp(-x)+25*np.sin(2*np.pi*9*x); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); y=s*.5+r.normal(size=len(x))*.35; return sosfilt(butter(2,[180,1900],"band",fs=SR,output="sos"),y)*np.minimum(1,x*40)*np.minimum(1,(l-x)*6)
pon(.5,rui(2.2,1500,5000,.3,3),.05,-.4); pon(2.55,rui(.25,900,4000,14),.25,-.2)
for k in("bh1","bh2","bh3"): pon(T[k]+.03,bar(300,1050,.16),.17); pon(T[k]+.55,boing(.4,170),.30); pon(T[k]+.55,rui(.2,60,700,16),.55)
b0_=E["beb"]
for i in range(10): pon(b0_+.1+i*.2,glu(230+18*i),.30,-.1)
m0=E["moja"]; pon(m0,rui(.55,900,7000,2.2,60),.55,-.1); pon(m0+.42,rui(.7,400,5200,5),.75,.3)
for i in range(8): pon(m0+1.0+i*.23,glu(700+90*(i%3)),.11,.35)
pon(m0+1.25,rui(.6,1500,6000,4,30)*(1+np.sin(2*np.pi*13*np.arange(int(.6*SR))/SR))/2,.35,.3)
q=E["inf"]
for a_,l_ in((.1,.45),(.75,.4),(1.35,.55)): pon(q+a_,rui(l_,1200,5200,.5,8),.16); pon(q+a_,bar(240+a_*170,330+a_*230,l_),.13)
pon(q+2.0,bar(620,760,.9,.04),.07); pon(T["bh5"]+.03,bar(300,1050,.13),.17); v_=E["vue"]; w_=E["cae"]; pon(v_,pedo(w_-v_),.30); pon(v_,bar(500,1500,1.2,.03),.05,.3); pon(v_+1.2,bar(1500,380,1.4,.03),.06,-.3)
pon(w_,rui(.4,50,700,10),1.1); pon(w_,boing(.6,120),.36)
for i in range(6): pon(w_+.8+i*.33,bar(2100+300*(i%2),2300+300*(i%2),.12),.035,(-1)**i*.5)
va=E["va"]
for i in range(7): pon(va+i*.14,rui(.07,150,1200,40),.55,.1+.1*i)
pon(E["fan"]-.5,rui(.4,1800,6500,6),.25,.7)
for i in range(6): pon(E["fan"]+.32*(i+1),rui(.07,300,2200,45),.35,.7-.08*i)
pon(T["c4"],bar(520,260,.7,.05),.10,.3); h=T["bh4"]; pon(h+.03,bar(260,1300,.5),.20); pon(h+.05,rui(.8,500,4500,2.5,8),.35,.2); pon(h+.5,bar(1300,420,.45),.10); pon(h+.95,rui(.3,60,700,12),1.0); pon(h+.97,boing(.5,140),.36); pon(E["sab"]+.05,rui(.3,700,4500,9),.4); pon(E["quita"],rui(.45,900,5500,5,10),.35)
f_=E["fie"]
for i in range(16): pon(f_+.1+i*.06,bar(r.uniform(2000,3800),r.uniform(2200,4000),.12),.03,r.uniform(-.6,.6))
for k in("ch1","ch2"): pon(T[k]+.03,bar(520,1700,.16),.13,.3); pon(T[k]+.6,boing(.35,260),.26,.3)
f=wave.open("m.wav"); z_=np.frombuffer(f.readframes(f.getnframes()),np.int16).reshape(-1,2)/32768; z_=np.pad(z_,((0,max(0,n-len(z_))),(0,0)))[:n]; hp=butter(2,45,"high",fs=SR,output="sos"); z_=sosfilt(hp,z_,axis=0); z_=z_/np.sqrt(np.mean(z_**2))*.085
e=np.convolve(abs(voz).mean(1),np.ones(9000)/9000,"same"); du=(1-.42*np.minimum(1,e*14))[:,None]; mix=voz+z_*du+fx*.62; g=int(.8*SR); mix[-g:]*=np.linspace(1,0,g)[:,None]; mix=np.tanh(mix*1.15)*.85
f=wave.open("a.wav","w"); f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR); f.writeframes((mix*32767).astype(np.int16).tobytes()); f.close()
rm=lambda x:round(float(np.sqrt(np.mean(x**2))),3); print("DUR",round(DUR,2),"voz",rm(voz[abs(voz[:,0])>.01]),"musica",rm(z_),"pico",round(float(abs(mix).max()),2)); print("musica por escena",[rm(z_[int(E[i]*SR):int((E[i+1] if i<5 else DUR)*SR)]) for i in range(1,6)])
