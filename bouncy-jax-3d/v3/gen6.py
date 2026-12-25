import torch,soundfile as sf,sys,time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
m=Qwen3TTSModel.from_pretrained("mod",device_map="cpu",dtype=torch.bfloat16)
B="¡Mira, Copito! ¡Una estrella fugaz! ¡Uy, se cayó del cielo! Hola, estrellita. ¿Por qué lloras? No llores. ¡Nosotros te ayudamos! ¡Uno, dos, tres, a saltar! ¡Ay, está muy alto! ¡Ahora, Copito, salta! ¡Casi, casi! ¡Ya sé! ¡Vamos a hacer un cohete! ¡Todos a bordo! ¡Tres, dos, uno, despegue! ¡Guau! ¡Estamos en el espacio! ¡Hola, señora Luna! ¡Mira, ahí está tu familia! ¡Adiós, estrellita! Buenas noches, amiguitos."
V={"D":(B,"Un niño pequeño de seis años, latinoamericano, voz dulce, tierna y clara, natural como una conversación real. Cariñoso, curioso y juguetón, emocionado sin gritar."),
"E":(B,"Voz de personaje de película animada: un niño de seis años, latino neutro, voz aguda y brillante, muy expresivo y gracioso, con cariño, pausas naturales y una sonrisa en la voz."),
"S":("Me perdí. Quiero volver a mi casa. ¿De verdad? ¡Mamá! ¡Gracias, amigos! ¡Los quiero mucho!","Una estrellita bebé de cuento: voz de niña de cuatro años, muy aguda, delicada y tierna, primero triste y luego feliz."),
"R":("¡Ja, ja, ja, ja, ja! ¡Sí! ¡Un cohete! ¡Qué bonito!","Un conejito pequeño: voz de niño de tres años, muy aguda, risueña y adorable, risa contagiosa. Pronuncia muy claro y despacio.")}
for k in sys.argv[1:]:
    t=time.time(); SD=int(__import__("os").environ["SD"]); torch.manual_seed(SD); w,sr=m.generate_voice_design(text=V[k][0],language="Spanish",instruct=V[k][1]); sf.write(f"{k}_{SD}.wav",w[0],sr); print(k,round(len(w[0])/sr,1),"s en",round(time.time()-t),flush=True)
