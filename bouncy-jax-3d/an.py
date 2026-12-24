import sys,wave,numpy as np
exec(open("bj.py").read())
a=sys.argv; FR=24; DUR=10.4; TV=[.45,2.75,4.45,5.75,7.05,8.35]
def rd(i):
    w=wave.open(f"voz/c{i+1}.wav"); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768,w.getframerate()
W=[rd(i) for i in range(6)]
def env(t):
    for (v,sr),t0 in zip(W,TV):
        i=int((t-t0)*sr)
        if 0<=i<len(v): return min(1,float(np.sqrt(np.mean(v[max(0,i-500):i+500]**2)))*7)
    return 0
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def pop(x):
    if x<=0: return .001
    return 1 if x>.7 else 1+2.2*(min(x/.7,1)-1)**3+1.2*(min(x/.7,1)-1)**2
CONF=[]; random.seed(3)
for i in range(70):
    o=box((0,0,-5),(.12,.02,.08),random.choice(FL+[mat("28","28B4F0"),mat("ff","FF4F7B")]),bev=0); CONF.append((o,random.uniform(-2.6,2.6),random.uniform(-1.6,1.4),random.uniform(0,1.6),random.uniform(1.6,2.6),random.random()*6))
def pose(t):
    x=-4.2*(1-ss(t/1.0))**1.6; v=1-ss(t/1.0); j=0; sq=0
    for t0,h in((1.0,.16),(TV[2]-.12,.32),(TV[3]-.12,.32),(TV[4]-.12,.34),(TV[5]-.1,.38),(TV[5]+.7,.35)):
        u=(t-t0)/.55
        if 0<u<1: j=max(j,h*4*u*(1-u))
        for c in(t0-.06,t0+.6): sq=max(sq,.085*math.exp(-((t-c)/.07)**2))
    idle=.018*sin(t*5.2); R.location=(x,0,j); R.rotation_euler=(0,v*.16,-v*.75)
    if t>TV[5]: R.rotation_euler[2]=2*pi*ss((t-TV[5]+.05)/.75)
    B.scale=(1+sq*.6,1+sq*.6,1-sq+idle*.6); B.location=(0,0,.62-sq*.25)
    e=env(t); N.rotation_euler=(.05*sin(t*3)-.10*e*.5,.09*sin(t*2.3+.5),.10*sin(t*1.5)); setmouth(.35+.65*e)
    b=min(abs(t-c) for c in(.2,1.9,3.9,5.3,7.9,9.6)); k=.08+.92*ss(b/.09)
    for o in EYE:
        o.scale=(1,1,max(k,.2))
        for h in o.children: h.hide_render=k<.3
    for o in LID: o.hide_render=k>=.3
    for i,o in enumerate(EAR): o.rotation_euler[1]=(-1,1)[i]*(1.25+.10*sin(t*6)+.5*j)
    for i,o in enumerate(LEG): o.rotation_euler=((.55*sin(t*9+i*pi) if v>.02 else 0)*min(1,v*2)-.25*j*(1,-1)[i],0,0)
    tail[0].rotation_euler=(0,0,.5*sin(t*7))
    ola=ss((t-.7)/.3)*(1-ss((t-2.5)/.3)); up=ss((t-TV[5]+.1)/.25); l=.35+.1*sin(t*3)+1.0*v
    r=l+(2.45+.32*sin(t*13)-l)*ola; lft=l
    for q in range(3): 
        g=ss((t-TV[2+q]+.2)/.2)*(1-ss((t-TV[2+q]-.75)/.25)); lft=lft+(2.35-lft)*g if q==0 else lft; r=r+(2.35-r)*g if q==2 else r
        if q==1: r+=(2.6-r)*g; lft+=(2.6-lft)*g
    j2=ss((t-2.7)/.25)*(1-ss((t-4.0)/.25)); r+=(1.15-r)*j2; lft+=(1.15-lft)*j2
    r+=(2.6+.2*sin(t*12)-r)*up; lft+=(2.6+.2*sin(t*12+1)-lft)*up
    ARM[1].rotation_euler=(-.25,-r,0); ARM[0].rotation_euler=(-.25,lft,0)
    for i,o in enumerate(NUM):
        z=pop(t-TV[2+i]+.02); o.scale=(z,)*3; o.location=(-1.45+1.45*i,-.1,4.98+.07*sin(t*4+i)+(.25*abs(sin((t-TV[5])*6+i*.6)) if t>TV[5] else 0)); o.rotation_euler=(pi/2,.09*sin(t*3+i*2),0)
        o.hide_render=t<TV[2+i]-.02
    for o,cx,cy,d,sp_,ph in CONF:
        u=t-TV[5]-d*.55; o.location=(cx+.2*sin(u*3+ph),cy,6.6-u*sp_*1.4) if u>0 else (0,0,-5); o.rotation_euler=(u*5+ph,u*4,ph)
    for i,o in enumerate(CL): o.location[0]+=0
    p=ss((t-3.9)/.8); q=ss((t-8.2)/1.6); cam.location=(1.5-1.5*ss(t/3.5)+.25*sin(t*.6),-8.0-2.3*p+.6*q,2.1+.2*p); tgt.location=(x*.35*(1-ss(t/1.2)),0,2.05+.55*p-.1*q); cam.data.lens=40
sc.render.resolution_x,sc.render.resolution_y=576,1024; sc.cycles.samples=10; sc.render.threads_mode="FIXED"
if a[1]=="t":
    sc.render.threads=4
    for t in map(float,a[2:]): pose(t); sc.render.filepath=__import__("os").path.abspath(f"t_{t:05.2f}.png"); bpy.ops.render.render(write_still=True)
else:
    import os; k,n=int(a[1]),int(a[2]); sc.render.threads=2; sc.render.image_settings.color_mode="RGB"
    for f in range(k,int(DUR*FR),n):
        p=f"./f/{f:04d}.png"
        if os.path.exists(p): continue
        pose(f/FR); sc.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True)
