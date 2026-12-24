import soundfile as sf,numpy as np,sys,os
S={"B":[0,2.3,4.5,5.8,7.0,8.8,9.9,12.0,13.6,14.7,15.3,16.7],"C":[0,2.0,3.9,4.9,5.9,7.3,8.5,10.5,11.9,13.1,13.9,15.0]}
for k in S:
    x,sr=sf.read(f"voces_v2/{k}.wav"); e=np.convolve(abs(x),np.ones(480)/480,"same"); c=[0]
    for t in S[k][1:]: a,b=int((t-.4)*sr),int((t+.08)*sr); c.append(a+int(np.argmin(e[a:b])))
    c.append(len(x)); os.makedirs(f"voz{k}",exist_ok=True); g=abs(x).max(); o=[]
    for i,(a,b) in enumerate(zip(c,c[1:])):
        y=x[a:b]; q=np.where(e[a:b]>.012*e.max())[0]; y=y[max(0,q[0]-500):q[-1]+1200].copy(); n=240; y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); o.append((a+max(0,q[0]-500))/sr); sf.write(f"voz{k}/{i}.wav",y/g*.9,sr,subtype="PCM_16"); print(k,i,round(o[-1],2),round(len(y)/sr,2))
