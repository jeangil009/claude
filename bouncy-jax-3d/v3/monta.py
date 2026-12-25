import numpy as np,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
exec(open("tiempos.py").read()); FR=24; W,H=1920,1080; N=int(DUR*FR); F=lambda s:ImageFont.truetype("../ArchivoBlack-Regular.ttf",max(2,int(s))); L=ImageDraw.Draw(Image.new("L",(1,1))); KS=sorted(T,key=T.get)
def linea(d,x,y,ws,fo,sz,col,bor="#1B1B4B"):
    for w,c_ in zip(ws,col): d.text((x,y),w,font=fo,anchor="lm",fill=c_,stroke_width=int(sz*.14),stroke_fill=bor); x+=L.textlength(w,fo)+sz*.3
def cap(im,t):
    d_=ImageDraw.Draw(im)
    for i,k in enumerate(KS):
        t0=T[k]; f=min(t0+d[k]+.4,T[KS[i+1]]-.03 if i+1<len(KS) else 99)
        if not t0-.04<=t<f: continue
        ls=[l.split() for l in TX[k].split("|")]; ws=sum(ls,[]); tot=sum(map(len,ws)); u=(t-t0)/d[k]*tot; a=0; act=len(ws)-1
        for j,w in enumerate(ws):
            a+=len(w)
            if u<a: act=j; break
        sz=62*(1+.2*max(0,1-(t-t0+.04)/.14)); fo=F(sz); y=1010-(len(ls)-1)*sz*1.18; cx=W/2; ar={"b2":.68,"s0":.50,"b3":.68,"s1":.68}.get(k)
        if ar: y=80; cx=ar*W
         j=0; hi={"b":"#FFD23F","s":"#FFE98A","c":"#FFB3D1"}[k[0]]
        for l in ls:
            tw=sum(L.textlength(w,fo) for w in l)+sz*.3*(len(l)-1); linea(d_,cx-tw/2,y,l,fo,sz,[hi if j+q==act else "white" for q in range(len(l))]); j+=len(l); y+=sz*1.18
    return im
def tit(im,t):
    for a,b,fs in((.25,1.95,(("LA ESTRELLITA",120,400,"#FFD23F"),("PERDIDA",150,545,"white"))),(E["fin"]+.35,99,(("FIN",190,860,"#FFD23F"),))):
        if a<=t<b:
            u=min(1,(t-a)/.35); z=u*u*(3-2*u)*(1+.18*np.exp(-5*(t-a))*np.sin(12*(t-a))); o=min(1,(b-t)/.25); la=Image.new("RGBA",im.size,(0,0,0,0)); d_=ImageDraw.Draw(la)
            for s,q,y,c_ in fs: d_.text((W*.76 if s=="FIN" else W/2,y),s,font=F(q*z),anchor="mm",fill=c_,stroke_width=int(q*.13*z),stroke_fill="#1B1B4B")
            la.putalpha(la.getchannel("A").point(lambda v:int(v*o))); im=Image.alpha_composite(im.convert("RGBA"),la).convert("RGB")
    return im
CO=[E[i] for i in range(2,10) if i!=7]
def main(out,a=0,b=N):
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FR} -i - -ss {a/FR} -i a.wav -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest".split()+[out],stdin=subprocess.PIPE); fal=0
    for k in range(a,b):
        g=k
        while not os.path.exists(f"g/{g:05d}.png"): g-=1
        fal+=g!=k; t=k/FR; im=Image.open(f"g/{g:05d}.png").convert("RGB").resize((W,H),Image.LANCZOS); im=tit(cap(im,t),t); br=min(1,t/.4,max(0,(DUR-t)/.6))
        for c_ in CO: br=min(br,.35+.65*min(1,abs(t-c_)/.12))
        if br<1: im=im.point(lambda v:int(v*br))
        p.stdin.write(im.tobytes())
    p.stdin.close(); print("ffmpeg",p.wait(),"cuadros",b-a,"faltantes",fal)
if __name__=="__main__": main(sys.argv[1],*map(int,sys.argv[2:]))
