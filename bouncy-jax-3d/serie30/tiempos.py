# frases y tiempos de un capitulo; CAP viene de quien lo ejecuta
import wave as _w,numpy as _n,os as _o
FI={}; TX={}; T={}; E={}; HB=[]; HC=[]
import re as _r
exec(open("guiones.py").read())
def _l(k):                                                    # sin voz todavia: silencio de duracion estimada
    f=f"voz/{CAP}/{FI.get(k,k)}.wav"
    if not _o.path.exists(f): return _n.zeros(int(24000*(.35+len(TX[k])/15))),24000
    q=_w.open(f); return _n.frombuffer(q.readframes(q.getnframes()),_n.int16)/32768,q.getframerate()
for _p0,_t in G.get(CAP,{}).items():
    for _i,_q in enumerate(_r.findall(r"[^.!?]+[.!?]+",_t)): TX[f"{_p0.lower()}{_i}"]=_q.strip().upper()
def carga():
    global ON,d
    ON={k:_l(k) for k in TX}; d={k:len(v)/s for k,(v,s) in ON.items()}
carga()
def _p(k,t): T[k]=t; return t+d[k]
def env(q,t):
    for k,t0 in T.items():
        if k[0]==q and 0<=t-t0<d[k]: v,sr=ON[k]; i=int((t-t0)*sr); return min(1,float(_n.sqrt(_n.mean(v[max(0,i-500):i+500]**2)))*4.6)
    return 0
exec(open(f"t_{CAP}.py").read())
