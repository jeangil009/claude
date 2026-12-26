# todas las voces de la semana, una por una; salta las que ya existen
import torch,soundfile as sf,sys,time,os
from qwen_tts import Qwen3TTSModel
exec(open("../serie/guiones.py").read()); torch.set_num_threads(2); import gc; m=Qwen3TTSModel.from_pretrained("mod",device_map="cpu",dtype=torch.bfloat16)
for sd in map(int,sys.argv[1].split(",")):
    for cap,ps in G.items():
        for p,tx in ps.items():
            f=f"../serie/voz/{cap}_{p}_{sd}.wav"
            if os.path.exists(f) or (len(sys.argv)>2 and f"{cap}_{p}" not in sys.argv[2].split(",")): continue
            t=time.time(); torch.manual_seed(sd); w,sr=m.generate_voice_design(text=tx,language="Spanish",instruct={"B":IB,"C":IC,"D":ID,"O":IO,"M":IM}[p]); sf.write(f,w[0],sr); print(cap,p,sd,round(len(w[0])/sr,1),"s en",round(time.time()-t),flush=True)
# Copito: mas tomas, porque es el que menos se entiende
