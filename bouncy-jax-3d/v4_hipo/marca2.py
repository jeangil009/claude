from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math
F=lambda s:ImageFont.truetype("../ab.ttf",s); NA="#1B1B4B"
im=Image.open("ban.png").convert("RGB"); d=ImageDraw.Draw(im)
def pal(x0,y,s,sz,cols,sub=1.0):
    f=F(sz); w=sum(d.textlength(c,f) for c in s)+sz*.04*(len(s)-1); x=x0-w/2; L=[]
    for i,c in enumerate(s): L.append((x,y+(-1)**i*sz*.035,c,cols[i%len(cols)])); x+=d.textlength(c,f)+sz*.04
    for dy in range(int(sz*.09),-1,-2):
        for a,b,c,_ in L: d.text((a,b+dy),c,font=f,anchor="lm",fill=NA,stroke_width=int(sz*.13),stroke_fill=NA)
    for (a,b,c,_),(a2,b2,c2,_) in zip(L,L[1:]): d.rectangle((a+d.textlength(c,f)-sz*.12,b-sz*.12,a2+sz*.12,b+sz*.42),fill=NA)
    for a,b,c,k in L:
        d.text((a,b),c,font=f,anchor="lm",fill=NA,stroke_width=int(sz*.05),stroke_fill=NA)
        if c=="O": q=d.textlength(c,f); d.ellipse((a+q*.33,b-sz*.17,a+q*.67,b+sz*.17),fill=NA)
        d.text((a,b),c,font=f,anchor="lm",fill=k)
pal(1280,628,"BOUNCY",168,["#FFD23F","#FF7FB8","#FFFFFF","#7BE06A","#FFA53A","#8FD8FF"]); pal(1280,768,"JAX",150,["#FFD23F","#FF7FB8","#FFFFFF"])
f=F(38); s="CUENTOS PARA REÍR Y SOÑAR"; w=d.textlength(s,f); d.rounded_rectangle((1280-w/2-30,860,1280+w/2+30,922),31,fill="#7B3BD6",outline="white",width=5); d.text((1280,890),s,font=f,anchor="mm",fill="white")
im.save("../Bouncy_Jax_banner.jpg",quality=92); im.crop((507,509,2053,932)).save("ban_movil.png"); im.crop((0,509,2560,932)).save("ban_pc.png")
N=1600; b=Image.new("RGB",(N,N),"#25B7F2"); q=ImageDraw.Draw(b)
for k in range(12): a=k*math.pi/6; q.polygon([(N/2,N/2)]+[(N/2+N*math.cos(a+e),N/2+N*math.sin(a+e)) for e in(0,math.pi/12)],fill="#5CD0FB")
b=b.resize((800,800),Image.LANCZOS); a=Image.open("ava.png"); al=a.getchannel("A"); h=al.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2)); b.paste("white",mask=h); b.paste(a,mask=al); b.save("../Bouncy_Jax_perfil.png")
m=Image.new("L",(800,800)); ImageDraw.Draw(m).ellipse((0,0,799,799),fill=255); z=Image.new("RGB",(2560,1950),"white"); z.paste(Image.open("ban_pc.png"),(0,20)); z.paste(Image.open("ban_movil.png"),(0,470)); z.paste(b.resize((420,420)),(1700,470),m.resize((420,420))); z.paste(im.resize((1770,995)),(0,930)); y=b.resize((98,98)); z.paste(y,(2250,620),m.resize((98,98))); z.save("marca.png")
