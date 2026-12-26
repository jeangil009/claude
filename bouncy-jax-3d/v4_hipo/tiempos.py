import wave as _w,numpy as _n,os as _o
TX={"b0":"¡HOLA, COPITO!|¿JUGAMOS?","bh1":"¡HIP!","c0":"¿QUÉ FUE ESO?","b1":"¡AY, NO!|¡TENGO HIPO!","bh2":"¡HIP!","c1":"¡TOMA AGUA!","b2":"¡YA ESTÁ!","bh3":"¡HIP!","b3":"¡PERDÓN, COPITO!","c2":"¡NO RESPIRES!","bh5":"¡HIP!","b4":"¡AY, QUÉ MAREO!","c3":"¡YA SÉ!|¡UN SUSTO!","c4":"¡BUUU!","b5":"¡QUÉ LINDO|FANTASMITA!","bh4":"¡HIP!","c5":"¡JA, JA, JA!","b6":"¡JA, JA, JA!","b7":"¡OYE!|¡YA NO TENGO HIPO!","c6":"¡LA RISA|LO CURÓ!","ch1":"¡HIP!","b8":"¡OH, NO!|¡AHORA TÚ!","ch2":"¡HIP!","c7":"¡JA, JA, JA!"}
FI={"bh5":"bh1","ch2":"ch1","c7":"c5"}                            # tomas que se repiten
def _l(k): q=_w.open(f"voz/{FI.get(k,k)}.wav"); return _n.frombuffer(q.readframes(q.getnframes()),_n.int16)/32768,q.getframerate()
ON={k:_l(k) for k in TX}; d={k:len(v)/s for k,(v,s) in ON.items()}; T={}; E={}
def _p(k,t): T[k]=t; return t+d[k]
E[1]=0; t=_p("b0",2.9)+.25; t=_p("bh1",t); t=max(t,T["bh1"]+.55)+.75; t=_p("c0",t)+.3; t=_p("b1",t)+.35; t=_p("bh2",t); t=max(t,T["bh2"]+.55)+.45
E[2]=t; t=_p("c1",t+.35)+.1; E["beb"]=t+.45; E["bebf"]=E["beb"]+2.1; t=_p("b2",E["bebf"]+.3)+.65; t=_p("bh3",t); E["moja"]=T["bh3"]+.08; t=E["moja"]+2.3; t=_p("b3",t)+.55
E[3]=t; t=_p("c2",t+.35)+.2; E["inf"]=t; t+=3.0; _p("bh5",t); E["vue"]=T["bh5"]+.15; E["cae"]=E["vue"]+2.6; t=_p("b4",E["cae"]+.9)+.6
E[4]=t; t=_p("c3",t+.3)+.15; E["va"]=t; E["fan"]=t+1.6; E["lleg"]=E["fan"]+1.9; t=_p("c4",E["lleg"]+.15)+.75; t=_p("b5",t)+.45; t=_p("bh4",t); E["sab"]=T["bh4"]+.95; t=_p("c5",E["sab"]+.8)+.0; E["quita"]=t; t=_p("b6",t+.55)+1.0
E[5]=t; t=_p("b7",t+.4)+.2; t=_p("c6",t)+.1; E["fie"]=t; t+=1.7; t=_p("ch1",t); t=max(t,T["ch1"]+.5)+.7; t=_p("b8",t)+.3; t=_p("ch2",t); t=max(t,T["ch2"]+.5)+.1; _p("c7",t); E["fin"]=t+.5; DUR=t+3.6
HB=[(T["bh1"],.55,.55),(T["bh2"],.70,.60),(T["bh3"],.35,.45),(T["bh4"],1.7,.95)]; HC=[(T["ch1"],.8,.6),(T["ch2"],.8,.6)]
def env(q,t):
    for k,t0 in T.items():
        if k[0]==q and 0<=t-t0<d[k]: v,sr=ON[k]; i=int((t-t0)*sr); return min(1,float(_n.sqrt(_n.mean(v[max(0,i-500):i+500]**2)))*4.6)
    return 0
