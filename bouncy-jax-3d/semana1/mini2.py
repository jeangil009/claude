# titulo: mini2.py CAP salida.jpg "TEXTO" x y tam giro color
from PIL import Image,ImageDraw,ImageFont
import re,sys; C,o,t,x,y,q,r=sys.argv[1:8]; c=sys.argv[8] if len(sys.argv)>8 else "#FFD23F"; x,y,q,r=int(x),int(y),int(q),float(r)
f=re.search(r'["\']([^"\']+\.(?:ttf|otf))["\']',open("monta.py").read()).group(1); im=Image.open(f"mini_{C}.png").convert("RGB"); g=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(g).multiline_text((x,y),t.replace("|","\n"),font=ImageFont.truetype(f,q),anchor="mm",align="center",spacing=q*.12,fill=c,stroke_width=int(q*.13),stroke_fill="#1B1B4B"); g=g.rotate(r,center=(x,y),resample=Image.BICUBIC); im.paste(g,(0,0),g); im.save(o,quality=94)
