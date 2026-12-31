import torch, soundfile as sf, sys
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
inst = "Hombre latinoamericano de unos 35 años, español neutro. Voz media, brillante y profesional, con carisma. Narrador de redes sociales que atrapa desde la primera frase: conversacional, expresivo, dicción clara, sin exagerar ni sonar a anuncio."
txt = ("Seis de la mañana. Sofía recorre la obra, como todos los días. "
       "En una columna ve una línea delgada. Ayer no estaba. "
       "La marca, la mide, y una hora después, ha crecido. "
       "Podría taparla con repello. Nadie lo notaría. "
       "Pero detiene los trabajos, saca a todos, y llama al ingeniero estructural. "
       "Una grieta que crece no se tapa. Se revisa.")
torch.manual_seed(11)
w, sr = m.generate_voice_design(text=txt, language="Spanish", instruct=inst)
sf.write(sys.argv[1], w[0], sr); print(len(w[0])/sr)
