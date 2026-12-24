import numpy as np,soundfile as sf,pyworld as pw,subprocess,json,sys
from kokoro_onnx import Kokoro
v=np.fromfile("ef_dora.bin",np.float32).reshape(-1,1,256); np.savez("voces.npz",ef_dora=v)
K=Kokoro("kok.onnx","voces.npz")
def nino(x,sr,f=335,form=1.20):
    x=x.astype(np.float64); f0,t=pw.harvest(x,sr,f0_floor=80,f0_ceil=700); sp=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr)
    m=np.exp(np.mean(np.log(f0[f0>0]))); g=np.where(f0>0,f*(np.maximum(f0,1)/m)**1.15,0)
    n=sp.shape[1]; i=np.arange(n)/form; I=np.clip(i,0,n-1); lo=I.astype(int); hi=np.minimum(lo+1,n-1); r=I-lo
    C=np.ascontiguousarray; y=pw.synthesize(C(g),C(np.exp((1-r)*np.log(sp[:,lo])+r*np.log(sp[:,hi]))),C((1-r)*ap[:,lo]+r*ap[:,hi]),sr); return y,m
def corta(y,sr):
    e=np.convolve(abs(y),np.ones(400)/400,'same'); k=np.where(e>.02*e.max())[0]; y=y[max(0,k[0]-300):k[-1]+900]; return y/abs(y).max()*.9
T=["¡Mira, mi globo!","¡Ay, no! ¡Se me escapa!","¡Vuelve aquí, globito!","¡Salto!","¡A volar!","¡Yupi! ¡Estoy volando!","¡Hola, pajarito!","¡Ay, ay, ay!","¡Otra vez! ¡Otra vez!"]
import os; os.makedirs("nino",exist_ok=True)
for i,tx in enumerate(T):
    a,sr=K.create(tx,voice="ef_dora",speed=.86,lang="es"); y,m=nino(np.asarray(a),sr,325,1.17); sf.write(f"nino/{i}.wav",corta(y,sr),sr)
