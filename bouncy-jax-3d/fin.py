import numpy as np,wave,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
FR=24;DUR=10.4;N=int(DUR*FR);SR=44100;TV=[.45,2.75,4.45,5.75,7.05,8.35]
TX=["¡HOLA! ¡SOY|BOUNCY JAX!","¿CONTAMOS|JUNTOS?","¡UNO!","¡DOS!","¡TRES!","¡MUY BIEN!"]
n=int(SR*DUR); mus=np.zeros(n); fx=np.zeros(n); voz=np.zeros(n)
def nota(b,t,f,d,a,dec=5,h=(1,.35,.12)):
    i=int(t*SR); m=min(int(d*SR),n-i)
    if m<=0: return
    x=np.arange(m)/SR; b[i:i+m]+=a*sum(k*np.sin(2*np.pi*f*(j+1)*x) for j,k in enumerate(h))*np.exp(-dec*x)*np.minimum(1,x*300)*np.minimum(1,(m-np.arange(m))/600)
mid=lambda k:440*2**((k-69)/12)
bt=.3; ac=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)]
for b in range(int(DUR/bt)):
    c=ac[(b//8)%4]; t=b*bt
    if b%4==0: nota(mus,t,mid(c[0]-24),.5,.22,4)
    if b%2==1:
        for k in c: nota(mus,t,mid(k),.25,.05,11)
    if b%2==0: nota(mus,t,mid(c[(b//2)%3]+12),.4,.09,8)
r=np.random.default_rng(1)
m=int(.9*SR); w=np.convolve(r.normal(size=m),np.ones(30)/30,'same'); fx[:m]+=w*np.hanning(m)*.5
for i,t in enumerate(TV[2:5]):
    for j,k in enumerate((72+2*i,79+2*i)): nota(fx,t-.05+.06*j,mid(k),.5,.16,7)
for j,k in enumerate((72,76,79,84,88)): nota(fx,TV[5]-.1+.08*j,mid(k),.8,.13,4)
D=[]
for i,t in enumerate(TV):
    q=wave.open(f"voz/c{i+1}.wav"); v=np.frombuffer(q.readframes(q.getnframes()),np.int16)/32768; s=q.getframerate(); D.append(len(v)/s)
    v=np.interp(np.arange(int(len(v)/s*SR))/SR,np.arange(len(v))/s,v); v=v/abs(v).max()*.85; k=int(t*SR); voz[k:k+len(v)]+=v[:n-k]
e=np.convolve(abs(voz),np.ones(6000)/6000,'same'); mix=voz+mus*(.75-.45*np.minimum(1,e*8))+fx; f=int(.5*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*.95)*.9
q=wave.open("a.wav","w"); q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR); q.writeframes((mix*32767).astype(np.int16).tobytes()); q.close()
W,H=1080,1920; F=lambda s:ImageFont.truetype("ArchivoBlack-Regular.ttf",s); L=ImageDraw.Draw(Image.new("L",(1,1)))
def cap(im,t):
    for i,t0 in enumerate(TV):
        fin=min(t0+D[i]+.45,TV[i+1]-.05 if i<5 else 9)
        if not t0-.05<=t<fin: continue
        ls=[l.split() for l in TX[i].split("|")]; ws=[w for l in ls for w in l]; tot=sum(map(len,ws)); u=(t-t0)/D[i]*tot; a=0; act=len(ws)-1
        for j,w in enumerate(ws):
            a+=len(w)
            if u<a: act=j;break
        z=1+.25*max(0,1-(t-t0+.05)/.15); sz=int((92 if len(ls)>1 else 118)*z); fo=F(sz); d=ImageDraw.Draw(im); y=1600; j=0
        for l in ls:
            sp=sz*.3; tw=sum(L.textlength(w,fo) for w in l)+sp*(len(l)-1); x=W/2-tw/2
            for w in l:
                d.text((x,y),w,font=fo,anchor="lm",fill="#FFD23F" if j==act else "white",stroke_width=int(sz*.13),stroke_fill="#14213D"); x+=L.textlength(w,fo)+sp; j+=1
            y+=sz*1.12
    return im
out=sys.argv[1]; p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FR} -i - -i a.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest".split()+[out],stdin=subprocess.PIPE)
for k in range(N):
    g=k
    while not os.path.exists(f"f/{g:04d}.png"): g-=1
    p.stdin.write(cap(Image.open(f"f/{g:04d}.png").convert("RGB").resize((W,H),Image.LANCZOS),k/FR).tobytes())
p.stdin.close(); print("ffmpeg",p.wait())
