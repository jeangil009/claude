from PIL import Image,ImageDraw,ImageFont
import re
s=open("monta.py").read(); f=re.search(r'["\']([^"\']+\.(?:ttf|otf))["\']',s).group(1)
im=Image.open("mini.png").convert("RGB"); d=ImageDraw.Draw(im)
def tx(x,y,t,q,c,r=0):
    fo=ImageFont.truetype(f,q); g=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(g).text((x,y),t,font=fo,anchor="mm",fill=c,stroke_width=int(q*.13),stroke_fill="#1B1B4B"); g=g.rotate(r,center=(x,y),resample=Image.BICUBIC); im.paste(g,(0,0),g)
tx(905,175,"¡HIP!",215,"#FFD23F",6)
im.save("miniatura_El_hipo.jpg",quality=94)
