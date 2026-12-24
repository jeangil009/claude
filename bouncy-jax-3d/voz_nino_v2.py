import torch,soundfile as sf,sys,time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4); t=time.time()
m=Qwen3TTSModel.from_pretrained("mod",device_map="cpu",dtype=torch.bfloat16); print("carga",round(time.time()-t),flush=True)
TX="¡Mira mi globo rojo! ¡Ay, no, se me escapa! ¡Espérame, globito, no te vayas! ¡Cuidado con los conos! ¡Allá voy! ¡Yupi, estoy volando! ¡Hola, pajarito! ¿Quieres jugar? ¡Oh, oh! ¡Qué divertido! ¡Otra vez, otra vez!"
V={"A":"Voz de un niño pequeño de seis años, latinoamericano, aguda, dulce y muy alegre. Habla con naturalidad y fluidez, emocionado, como si jugara en el parque, con risas en la voz y entonación muy expresiva de dibujo animado.",
"B":"Personaje de dibujos animados infantil: un niño travieso de siete años con acento latino neutro, voz aguda y clara, enérgico, divertido y natural, ritmo ágil y buena pronunciación.",
"C":"Voz infantil tierna y curiosa de un niño de cinco años, acento mexicano suave, aguda y cálida, se ríe con facilidad, habla con fluidez y mucha emoción."}
for k in sys.argv[1:]:
    t=time.time(); torch.manual_seed(7); w,sr=m.generate_voice_design(text=TX,language="Spanish",instruct=V[k]); sf.write(f"{k}.wav",w[0],sr); print(k,round(len(w[0])/sr,1),"s en",round(time.time()-t),flush=True)
