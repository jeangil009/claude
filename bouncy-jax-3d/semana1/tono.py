import soundfile as sf,numpy as np,glob
for f in sorted(glob.glob("voz/*_[BC]_*.wav")):      # tono medio por autocorrelacion
    x,sr=sf.read(f); L=int(.04*sr); o=[]
    for i in range(0,len(x)-2*L,L):
        z=x[i:i+2*L]; z=z-z.mean()
        if np.sqrt((z**2).mean())<.03: continue
        a=np.correlate(z,z,"full")[len(z)-1:]; lo_,hi=int(sr/700),int(sr/150); k=lo_+int(np.argmax(a[lo_:hi])); 
        if a[k]>.45*a[0]: o.append(sr/k)
    print(f[4:-4],round(np.median(o)),"Hz")
