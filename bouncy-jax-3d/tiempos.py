import wave as _w,numpy as _n
VOZ=[(.05,"¡MIRA,|MI GLOBO!"),(1.25,"¡AY, NO!|¡SE ME ESCAPA!"),(3.2,"¡VUELVE AQUÍ,|GLOBITO!"),(5.85,"¡SALTO!"),(8.35,"¡A VOLAR!"),(9.85,"¡YUPI! ¡ESTOY|VOLANDO!"),(12.2,"¡HOLA,|PAJARITO!"),(14.0,"¡AY, AY, AY!"),(17.2,"¡OTRA VEZ!|¡OTRA VEZ!")]
def _l(i):
    q=_w.open(f"nino/{i}.wav"); return _n.frombuffer(q.readframes(q.getnframes()),_n.int16)/32768,q.getframerate()
ONDA=[_l(i) for i in range(9)]
def env(t):
    for (t0,_),(v,sr) in zip(VOZ,ONDA):
        i=int((t-t0)*sr)
        if 0<=i<len(v): return min(1,float(_n.sqrt(_n.mean(v[max(0,i-500):i+500]**2)))*5)
    return 0
