import soundfile as sf,numpy as np,sys
B=[0,3.6,6.2,9.1,12.2,14.7,16.4,18.4,19.5,21.8,23.3,25.9,28.4,30.2,32.3,34.0]; RT=[float(x) for x in sys.argv[2].split(",")]
for f,S,K in((".../E5",B,[f"D b{i}" for i in range(16)]),(".../S5",[0,3.0,4.0,5.2],["s0","s1","s2","s3"]),(".../"+sys.argv[1],RT,["c0","c1","c2"])):
    x,sr=sf.read(f.replace("...","../v3")+".wav"); e=np.convolve(abs(x),np.ones(480)/480,"same"); c=[0]
    for t in S[1:]: a,b=int((t-.45)*sr),int((t+.10)*sr); c.append(a+int(np.argmin(e[a:b])))
    c.append(len(x)); g=abs(x).max()
    for k,(a,b) in zip(K,zip(c,c[1:])):
        y=x[a:b]; q=np.where(e[a:b]>.012*e.max())[0]; y=y[max(0,q[0]-500):q[-1]+1400].copy(); n=240; y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); sf.write("voz/"+k.replace(" ","")+".wav",y/abs(y).max()*.9,sr,subtype="PCM_16"); print(k,round(len(y)/sr,2),end="; ")
