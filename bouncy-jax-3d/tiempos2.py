import wave as _w,numpy as _n,os as _o
_T=["¡MIRA MI|GLOBO ROJO!","¡AY, NO!|¡SE ME ESCAPA!","¡ESPÉRAME,|GLOBITO!","¡NO TE VAYAS!","¡CUIDADO CON|LOS CONOS!","¡ALLÁ VOY!","¡YUPI!|¡ESTOY VOLANDO!","¡HOLA,|PAJARITO!","¿QUIERES|JUGAR?","¡OH, OH!","¡QUÉ|DIVERTIDO!","¡OTRA VEZ!|¡OTRA VEZ!"]
def _l(i):
    q=_w.open(f"voz{_o.environ['VOZ']}/{i}.wav"); return _n.frombuffer(q.readframes(q.getnframes()),_n.int16)/32768,q.getframerate()
ONDA=[_l(i) for i in range(12)]; _d=[len(v)/s for v,s in ONDA]
_t=[.03,1.35,3.05,0,5.45,8.05,9.65,11.75,0,14.05,16.45,0]
_t[7]=min(_t[7],13.85-_d[7]-_d[8]-.06); _t[1]=max(1.25,_d[0]+.08)
for i in range(1,12): _t[i]=max(_t[i],_t[i-1]+_d[i-1]+.06)
VOZ=list(zip(_t,_T))
def env(t):
    for (t0,_),(v,sr) in zip(VOZ,ONDA):
        i=int((t-t0)*sr)
        if 0<=i<len(v): return min(1,float(_n.sqrt(_n.mean(v[max(0,i-500):i+500]**2)))*5)
    return 0
