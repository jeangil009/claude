# corta las tomas en frases, en el punto mas silencioso cerca de cada inicio
import soundfile as sf,numpy as np
CT={"E_11":[("b0",0),("bh1",2.78),("b1",3.54),("bh2",5.78),("b2",6.52),("x",7.36),("bh3",8.18),("b3",8.9),("b4",10.34),("b5",11.68),("bh4",13.34),("b6",14.2),("b7",15.2),("b8",17.08)],"R_11":[("c0",0),("c1",1.78),("c2",3.34),("c3",5.22),("c4",7.5),("c5",8.52),("c6",11.1),("ch1",12.94)]}
for f,L in CT.items():
    x,sr=sf.read(f"voz/{f}.wav"); e=np.convolve(abs(x),np.ones(480)/480,"same"); c=[0]
    for _,t in L[1:]: a,b=int((t-.40)*sr),int((t+.10)*sr); c.append(a+int(np.argmin(e[a:b])))
    c.append(len(x))
    for (k,_),a,b in zip(L,c,c[1:]):
        y=x[a:b]; q=np.where(e[a:b]>.012*e.max())[0]; y=y[max(0,q[0]-500):q[-1]+1400].copy(); n=240; y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); sf.write(f"voz/{k}.wav",y/abs(y).max()*.9,sr,subtype="PCM_16"); print(k,round(len(y)/sr,2),end="; ")
