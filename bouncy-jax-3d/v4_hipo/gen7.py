import torch,soundfile as sf,sys,time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
m=Qwen3TTSModel.from_pretrained("mod",device_map="cpu",dtype=torch.bfloat16)
V={"E":("¡Hola, Copito! ¿Jugamos? ¡Hip! ¡Ay, no! ¡Tengo hipo! ¡Hip! ¡Ya está! ¡Se me quitó! ¡Hip! ¡Perdón, Copito! ¡Ay, qué mareo! ¡Qué lindo fantasmita! ¡Hip! ¡Ja, ja, ja, ja! ¡Oye! ¡Ya no tengo hipo! ¡Oh, no! ¡Ahora tú!","Voz de personaje de película animada: un niño de seis años, latino neutro, voz aguda y brillante, muy expresivo y gracioso, con cariño, pausas naturales y una sonrisa en la voz."),
"R":("¿Qué fue eso? ¡Toma agua! ¡No respires! ¡Ya sé! ¡Un susto! ¡Buuu! ¡Ja, ja, ja, ja! ¡La risa lo curó! ¡Hip!","Un conejito pequeño: voz de niño de tres años, muy aguda, risueña y adorable, risa contagiosa. Pronuncia muy claro y despacio.")}
k=sys.argv[1]
for sd in map(int,sys.argv[2].split(",")):
    t=time.time(); torch.manual_seed(sd); w,sr=m.generate_voice_design(text=V[k][0],language="Spanish",instruct=V[k][1]); sf.write(f"../b6/voz/{k}_{sd}.wav",w[0],sr); print(k,sd,round(len(w[0])/sr,1),"s en",round(time.time()-t),flush=True)
