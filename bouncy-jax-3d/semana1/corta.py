# corta una toma en frases usando el texto del guion y los tiempos de cada palabra
import soundfile as sf,numpy as np,sys,re,os,difflib,unicodedata
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
exec(open("guiones.py").read()); nz=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2); cap=sys.argv[1]; sem=dict(q.split("=") for q in sys.argv[2:]); os.makedirs(f"voz/{cap}",exist_ok=True)
for p,tx in G[cap].items():
    f=f"voz/{cap}_{p}_{sem.get(p,'11')}.wav"
    x,sr=sf.read(f); y=resample_poly(x,160,sr//100).astype(np.float32); ws=[w for s in W.transcribe(y,language="es",word_timestamps=True,initial_prompt=tx)[0] for w in s.words]
    fr=[q for q in re.findall(r"[^.!?]+[.!?]+",tx)]; A="".join(map(nz,fr)); B="".join(nz(w.word) for w in ws); tm=[w.start for w in ws for _ in nz(w.word)]
    m=difflib.SequenceMatcher(None,A,B,autojunk=False); mp={}
    for a,b,n in m.get_matching_blocks():
        for i in range(n): mp[a+i]=b+i
    e=np.convolve(abs(x),np.ones(480)/480,"same"); c=[0]; pos=0
    for q in fr[:-1]:
        pos+=len(nz(q)); k=next((j for j in range(pos,len(A)) if j in mp),None); t=tm[mp[k]]-(k-pos)*.06 if k is not None else len(x)/sr
        a,b=max(c[-1]+int(.15*sr),int((t-.40)*sr)),int((t+.10)*sr); c.append(a+int(np.argmin(e[a:b])) if b>a else a)
    c.append(len(x)); out=[]
    for i,(q,a,b) in enumerate(zip(fr,c,c[1:])):
        z=x[a:b]; on=np.where(e[a:b]>.012*e.max())[0]; z=z[max(0,on[0]-500):on[-1]+1400].copy(); n=240; z[:n]*=np.linspace(0,1,n); z[-n:]*=np.linspace(1,0,n); sf.write(f"voz/{cap}/{p.lower()}{i}.wav",z/abs(z).max()*.9,sr,subtype="PCM_16")
        h="".join(s.text for s in W.transcribe(np.pad(resample_poly(z,160,sr//100),4000).astype(np.float32),language="es")[0]).strip(); out.append(f"{p.lower()}{i} {len(z)/sr:.2f} «{q.strip()}» -> {h}")
    print(f,*out,sep="\n  ",flush=True)
