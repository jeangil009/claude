# corta una toma en frases usando el texto del guion y los tiempos de cada palabra
import soundfile as sf,numpy as np,sys,re,os,difflib,unicodedata
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
exec(open("guiones.py").read()); nz=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2); cap=sys.argv[1]; os.makedirs(f"voz/{cap}",exist_ok=True); import glob
for p,tx in G[cap].items():
    MJ={}
    for f in sorted(glob.glob(f"voz/{cap}_{p}_*.wav")):
        x,sr=sf.read(f); y=resample_poly(x,160,sr//100).astype(np.float32); ws=[w for s in W.transcribe(y,language="es",word_timestamps=True,initial_prompt=tx)[0] for w in s.words]
        fr=[q for q in re.findall(r"[^.!?]+[.!?]+",tx)]; A="".join(map(nz,fr)); B="".join(nz(w.word) for w in ws); tm=[w.start for w in ws for _ in nz(w.word)]
        m=difflib.SequenceMatcher(None,A,B,autojunk=False); mp={}
        for a,b,n in m.get_matching_blocks():
            for i in range(n): mp[a+i]=b+i
        e=np.convolve(abs(x),np.ones(480)/480,"same"); c=[0]; pos=0
        for q in fr[:-1]:
            pos+=len(nz(q)); k=next((j for j in range(pos,len(A)) if j in mp),None); t=tm[mp[k]]-(k-pos)*.06 if k is not None else len(x)/sr
            a,b=max(c[-1]+int(.15*sr),int((t-.40)*sr)),int((t+.10)*sr); c.append(a+int(np.argmin(e[a:b])) if b>a else a)
        c.append(len(x)); out=[]; pt=[]
        for i,(q,a,b) in enumerate(zip(fr,c,c[1:])):
            z=x[a:b]; on=np.where(e[a:b]>.012*e.max())[0]; 
            if len(on)<2400 or abs(z).max()==0: pt.append(0); out.append(f'VACIA {q}'); sf.write(f"voz/{cap}/_{p.lower()}{i}.wav",np.zeros(4800),sr); continue
            z=z[max(0,on[0]-500):on[-1]+1400].copy(); n=240; z[:n]*=np.linspace(0,1,n); z[-n:]*=np.linspace(1,0,n); sf.write(f"voz/{cap}/_{p.lower()}{i}.wav",z/abs(z).max()*.9,sr,subtype="PCM_16")
            h="".join(s.text for s in W.transcribe(np.pad(resample_poly(z,160,sr//100),4000).astype(np.float32),language="es")[0]).strip(); no=difflib.SequenceMatcher(None,nz(q),nz(h)).ratio(); pt.append(no); out.append(f"{no:.2f} {p.lower()}{i} {len(z)/sr:.2f} «{q.strip()}» -> {h}")
        m_=sum(pt)/len(pt); print(f,round(m_,2),*out,sep="\n  ",flush=True)
        for i in range(len(fr)):                         # se queda con la mejor version de cada frase
            if pt[i]>MJ.get(i,(-1,))[0]+(.04 if i in MJ else 0): MJ[i]=(pt[i],f); os.replace(f"voz/{cap}/_{p.lower()}{i}.wav",f"voz/{cap}/{p.lower()}{i}.wav")
    mejor=sum(v[0] for v in MJ.values())/len(MJ); gana=" ".join(f"{p.lower()}{i}={v[0]:.2f}" for i,v in sorted(MJ.items()) if v[0]<.8)
    print("ELEGIDA",gana,round(mejor,2),flush=True)
