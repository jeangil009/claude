import numpy as np,wave,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
FR=24;DUR=19.5;N=int(DUR*FR);SR=44100
exec(open('tiempos2.py').read()); TV=[a for a,_ in VOZ]
TX=[b for _,b in VOZ]
import warnings; from scipy.signal import butter,sosfilt,resample_poly
n=int(SR*DUR); voz=np.zeros(n); fx=np.zeros(n); D=[]; r=np.random.default_rng(2)
for (t,_),(v,s_) in zip(VOZ,ONDA):
    D.append(len(v)/s_); v=resample_poly(v,SR//300,s_//300); v=v/abs(v).max()*.9; k=int(t*SR); voz[k:k+len(v)]+=v[:n-k]
def pon(t,x,a): k=int(t*SR); x=x[:n-k]; fx[k:k+len(x)]+=a*x
def bar(f0,f1,d,vib=0,p=1): x=np.arange(int(d*SR))/SR; f=f0*(f1/f0)**((x/d)**p)*(1+vib*np.sin(2*np.pi*7*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x*80)*np.minimum(1,(d-x)*30)
def rui(d,lo,hi,dec): x=np.arange(int(d*SR))/SR; return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),r.normal(size=len(x)))*np.exp(-dec*x)*np.minimum(1,x*400)
pon(.95,bar(500,1500,.45),.16)                                   # se suelta
for t in(4.35,6.0): pon(t,bar(380,950,.24),.20)                  # saltos
for t in np.arange(3.0,8.2,.3): pon(t,rui(.22,1800,6000,14),.10) # patines
pon(8.7,rui(.7,700,4000,4),.35); pon(9.4,bar(900,1400,.12),.15)
for t in(12.0,12.25,13.5,17.55,17.75): 
    for j in range(2): pon(t+.09*j,bar(2600,3700,.07),.09)
pon(13.9,rui(.16,500,9000,32),1.3)                               # ¡pop!
pon(14.55,bar(1500,420,.72,.02),.24)                             # silbato de caída
pon(15.27,rui(.5,500,5000,9),.7)
for q in range(34): pon(15.3+abs(r.normal())*.55,bar(r.uniform(500,1100),r.uniform(300,480),.06),.10)
pon(16.5,bar(350,1100,.22),.22)
q=wave.open("m.wav"); z=np.frombuffer(q.readframes(q.getnframes()),np.int16).reshape(-1,2).mean(1)/32768; z=np.pad(z,(0,max(0,n-len(z))))[:n]; z=z/abs(z).max()
sos=butter(3,130,"high",fs=SR,output="sos"); e=np.convolve(abs(voz),np.ones(7000)/7000,'same')
mix_=voz+sosfilt(sos,z)*.62*(1-.45*np.minimum(1,e*8))+sosfilt(sos,fx)*.8; f=int(.35*SR); mix_[-f:]*=np.linspace(1,0,f); mix_=np.tanh(mix_*.9)*.9
q=wave.open("a.wav","w"); q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR); q.writeframes((mix_*32767).astype(np.int16).tobytes()); q.close()
print("rms voz/musica",np.sqrt(np.mean(voz[voz!=0]**2)),np.sqrt(np.mean((z*.62)**2)))
W,H=1080,1920; F=lambda s:ImageFont.truetype("ArchivoBlack-Regular.ttf",s); L=ImageDraw.Draw(Image.new("L",(1,1)))
def cap(im,t):
    for i,t0 in enumerate(TV):
        fin=min(t0+D[i]+.45,TV[i+1]-.05 if i<len(TV)-1 else 19.3)
        if not t0-.05<=t<fin: continue
        ls=[l.split() for l in TX[i].split("|")]; ws=[w for l in ls for w in l]; tot=sum(map(len,ws)); u=(t-t0)/D[i]*tot; a=0; act=len(ws)-1
        for j,w in enumerate(ws):
            a+=len(w)
            if u<a: act=j;break
        z=1+.25*max(0,1-(t-t0+.05)/.15); sz=int((88 if len(ls)>1 else 118 if len(TX[i])<12 else 96)*z); fo=F(sz); d=ImageDraw.Draw(im); y=1655; j=0
        for l in ls:
            sp=sz*.3; tw=sum(L.textlength(w,fo) for w in l)+sp*(len(l)-1); x=W/2-tw/2
            for w in l:
                d.text((x,y),w,font=fo,anchor="lm",fill="#FFD23F" if j==act else "white",stroke_width=int(sz*.13),stroke_fill="#14213D"); x+=L.textlength(w,fo)+sp; j+=1
            y+=sz*1.12
    return im
out=sys.argv[1]; p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FR} -i - -i a.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest".split()+[out],stdin=subprocess.PIPE)
for k in range(N):
    g=k
    while not os.path.exists(f"g/{g:04d}.png"): g-=1
    p.stdin.write(cap(Image.open(f"g/{g:04d}.png").convert("RGB").resize((W,H),Image.LANCZOS),k/FR).tobytes())
p.stdin.close(); print("ffmpeg",p.wait())
