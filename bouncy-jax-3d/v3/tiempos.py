import wave as _w,numpy as _n,os as _o
TX={"b0":"¡MIRA, COPITO!|¡UNA ESTRELLA FUGAZ!","b1":"¡UY, SE CAYÓ DEL CIELO!","b2":"HOLA, ESTRELLITA.|¿POR QUÉ LLORAS?","s0":"ME PERDÍ.|QUIERO VOLVER A MI CASA.","b3":"NO LLORES.|¡NOSOTROS TE AYUDAMOS!","s1":"¿DE VERDAD?","b4":"¡UNO, DOS, TRES,|A SALTAR!","c0":"¡JA, JA, JA!","b5":"¡AY, ESTÁ MUY ALTO!","b6":"¡AHORA, COPITO, SALTA!","b7":"¡CASI, CASI!","b8":"¡YA SÉ! ¡VAMOS A|HACER UN COHETE!","c1":"¡SÍ, UN COHETE!","b9":"¡TODOS A BORDO!","b10":"¡TRES, DOS, UNO,|DESPEGUE!","b11":"¡GUAU! ¡ESTAMOS|EN EL ESPACIO!","b12":"¡HOLA, SEÑORA LUNA!","b13":"¡MIRA, AHÍ ESTÁ|TU FAMILIA!","s2":"¡MAMÁ!","s3":"¡GRACIAS, AMIGOS!|¡LOS QUIERO MUCHO!","b14":"¡ADIÓS, ESTRELLITA!","c2":"¡QUÉ BONITO!","b15":"BUENAS NOCHES,|AMIGUITOS."}
_v=_o.environ.get("VOZ","D")
def _l(k):
    q=_w.open(f"voz/{_v if k[0]=='b' else ''}{k}.wav"); return _n.frombuffer(q.readframes(q.getnframes()),_n.int16)/32768,q.getframerate()
ON={k:_l(k) for k in TX}; d={k:len(v)/s for k,(v,s) in ON.items()}
if _o.path.exists("dur.json") and _v!="D":                      # la animacion se calcula con la voz D; otra voz conserva los inicios
    pass
T={}; E={}                                                       # inicio de cada frase, y de cada escena
def _p(k,t): T[k]=t; return t+d[k]
E[1]=0; t=_p("b0",3.0); E["cae"]=T["b0"]+1.0; t=max(t,E["cae"]+2.0)+.15; t=_p("b1",t)+.45
E[2]=t; t=_p("b2",t+.5)+.25; t=_p("s0",t)+.3; t=_p("b3",t)+.15; t=_p("s1",t)+.7
E[3]=t; t=_p("b4",t+.4); E["salto"]=t+.05; t=E["salto"]+1.75; t=_p("c0",t)+.1; t=_p("b5",t)+.4
E[4]=t; t=_p("b6",t+1.0); E["pum"]=t+.45; E["arb"]=E["pum"]+1.5; t=_p("b7",E["arb"]+1.35)+.75
E[5]=t; t=_p("b8",t+.7)+.1; t=_p("c1",t)+.25; E["nube"]=t; t+=3.6
E[6]=t; t=_p("b9",t+.5)+.45; t=_p("b10",t); E["des"]=t-.45; t=E["des"]+2.5
E["nubes"]=t; t+=2.6
E[7]=t; t=_p("b11",t+.6)+1.0; E["luna"]=t; t=_p("b12",t+.5)+1.6
E[8]=t; t=_p("b13",t+.7)+.15; t=_p("s2",t); E["abr"]=t+.5; t=_p("s3",t+2.3)+.4; E["adi"]=t; t=_p("b14",t+.2)+.2; t=_p("c2",t)+.9
E[9]=t; t=_p("b15",t+3.2)+.6; E["fin"]=t; DUR=t+2.6
def env(q,t):                                                    # apertura de boca de b, s o c
    for k,t0 in T.items():
        if k[0]==q and 0<=t-t0<d[k]:
            v,sr=ON[k]; i=int((t-t0)*sr); return min(1,float(_n.sqrt(_n.mean(v[max(0,i-500):i+500]**2)))*4.6)
    return 0
