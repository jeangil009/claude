# dibuja el mapa antiguo: mapa_roto.png, mapa.png y pedazo.png
from PIL import Image,ImageDraw,ImageFilter
import math,random
random.seed(3); W,H=1200,840; S=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(S)
b=[]; 
for i in range(200):
    u=i/50; k=int(u); f=u-k; x,y=((30+f*(W-60),30),(W-30,30+f*(H-60)),(W-30-f*(W-60),H-30),(30,H-30-f*(H-60)))[k]; b.append((x+random.uniform(-9,9),y+random.uniform(-9,9)))
d.polygon(b,fill="#F3DDA6"); 
for _ in range(60): x,y,r=random.uniform(60,W-60),random.uniform(60,H-60),random.uniform(8,46); d.ellipse((x-r,y-r,x+r,y+r),fill="#EBCF90")
d.line(b+[b[0]],fill="#B98A4A",width=10)
def blob(x,y,rx,ry,c,o="#7A5230",n=40,a=.12): p=[(x+rx*(1+a*math.sin(3*t+x)+a*.6*math.sin(5*t))*math.cos(t),y+ry*(1+a*math.sin(3*t+x)+a*.6*math.sin(5*t))*math.sin(t)) for t in[2*math.pi*i/n for i in range(n)]]; d.polygon(p,fill=c); d.line(p+[p[0]],fill=o,width=9,joint="curve")
blob(330,300,215,150,"#8FD07A"); 
for x,y in((200,330),(455,345),(330,385)): d.ellipse((x-34,y-44,x+34,y+40),fill="#FFF6E0",outline="#7A5230",width=7); d.ellipse((x-14,y-20,x+2,y-4),fill="#FF7FB0"); d.ellipse((x+2,y+6,x+18,y+22),fill="#4FC9C0")
G="#3FA978"; O="#23604A"                                      # dragon
def el(x,y,a,b_,c=G): d.ellipse((x-a,y-b_,x+a,y+b_),fill=c,outline=O,width=7)
d.polygon([(300,235),(215,165),(225,250),(265,265)],fill="#B79BFF",outline=O); d.polygon([(365,235),(450,165),(440,250),(400,265)],fill="#B79BFF",outline=O)
for x in(292,372): d.polygon([(x-16,150),(x+16,150),(x,98)],fill="#FF9A3D",outline=O)
el(332,265,52,58); el(332,265,28,40,"#FFF0B8"); el(332,188,68,54)
for x in(306,358): d.ellipse((x-15,168,x+15,200),fill="white",outline=O,width=4); d.ellipse((x-7,176,x+7,194),fill="#2B1B3A")
d.arc((306,194,358,226),20,160,fill=O,width=7)
P=[(985,700),(860,640),(800,520),(890,400),(830,270),(690,230),(580,290)]     # camino
def cr(u):
    n=len(P)-1; i=min(int(u*n),n-1); f=u*n-i; g=lambda k:P[max(0,min(n,k))]; a,b1,c,e=g(i-1),g(i),g(i+1),g(i+2); return tuple(.5*(2*b1[j]+(c[j]-a[j])*f+(2*a[j]-5*b1[j]+4*c[j]-e[j])*f*f+(3*b1[j]-a[j]-3*c[j]+e[j])*f**3) for j in(0,1))
for i in range(0,64,2): d.line([cr(i/64),cr((i+1.1)/64)],fill="#D8433F",width=13)
d.rectangle((960,690,1050,760),fill="#F2C46A",outline="#7A5230",width=7); d.polygon([(945,692),(1005,630),(1065,692)],fill="#C9504C",outline="#7A5230")
for x,y in((120,620),(200,700),(420,640),(560,720),(640,560),(300,560)): d.arc((x-34,y-16,x,y+16),180,360,fill="#5AA7D6",width=9); d.arc((x,y-16,x+34,y+16),180,360,fill="#5AA7D6",width=9)
# tres pruebas, en la esquina que se perdio (arriba a la derecha)
d.ellipse((800,90,900,190),fill="#FFFDF2",outline="#7A5230",width=7); d.line([(850,110),(850,160)],fill="#5E3FB0",width=9); d.ellipse((822,148,856,174),fill="#5E3FB0"); d.line([(850,110),(876,124)],fill="#5E3FB0",width=9)
d.ellipse((930,90,1030,190),fill="#FFD23F",outline="#7A5230",width=7); d.ellipse((956,120,970,138),fill="#5A3214"); d.ellipse((990,120,1004,138),fill="#5A3214"); d.pieslice((952,130,1008,178),0,180,fill="#C9504C")
d.ellipse((1060,90,1160,190),fill="#2C2272",outline="#7A5230",width=7); d.ellipse((1082,112,1138,168),fill="#FFE27A"); d.ellipse((1100,102,1152,156),fill="#2C2272")
S.save("mapa.png")
C=[(742,0)]; y=0
for i in range(1,15): C.append((742+i*33+random.uniform(-10,10),120*(i/14)**.6*1.0+165*(i/14)+(18 if i%2 else -14)))
C+= [(W,290),(W,0)]; M=Image.new("L",(W,H),0); ImageDraw.Draw(M).polygon([(742,0),(752,90),(738,150),(765,205),(840,232),(905,216),(980,246),(1050,226),(1120,250),(W,236),(W,0)],fill=255)
z=Image.new("RGBA",(W,H),(0,0,0,0)); Image.composite(z,S,M).save("mapa_roto.png"); Image.composite(S,z,M).crop((720,20,1200,270)).save("pedazo.png")
