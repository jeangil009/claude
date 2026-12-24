import sys; ARGS=sys.argv[:]; exec(open("bj.py").read())
import os
from mathutils import Matrix,Euler
FR=24; DUR=19.5; HERE=os.path.abspath(".")
exec(open("tiempos2.py").read())   # VOZ=[(t,archivo,texto)], env(t)
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
w=lambda t,a,b,f=.2:ss((t-a)/f)*(1-ss((t-b)/f))
mix=lambda a,b,k:a+(b-a)*k
for o in NUM: bpy.data.objects.remove(o)
# mundo más largo
box((75,20,-.25),(60,60,.5),G,bev=0); box((60,-1.1,-.02),(60,3.8,.08),M["ac"],bev=0); box((60,-4.5,-.015),(60,3.0,.08),M["calle"],bev=0); box((60,1.0,.05),(60,.22,.2),M["bord"],bev=0)
C1=["FF8A5C","FFD25A","6CC5E9","F78FB3","9ADBA5","B79CF0"]; C2=["7A3FD0","E2574C","F5F0E6","5B6FD8"]
x=9.9
for i in range(8): casa(x,9+i%2,2.9,(3.4,4.7,2.9,4.1)[i%4],C1[(i+2)%6],C2[i%4],2 if i%2==0 else 3); x+=3.3
x=-9.9
for i in range(4): casa(x,9+i%2,2.9,(4.4,3.2,4.8,3)[i%4],C1[(i+1)%6],C2[(i+1)%4],2); x-=3.3
for i,x in enumerate((-16,-9.4,9.5,15.6,22.6,28)): palma(x,2.7,4.5+.4*(i%2))
for i,x in enumerate((-18,-13.4,-11.4,-7.8,7.5,12,13.8,17.8,20.2,25,27)):
    y=4.4+i%3; cyl((x,y,0),(x,y,1.1),.16,TR)
    for dx,dz,r in[(0,1.7,.75),(-.45,1.4,.5),(.45,1.45,.52)]: ell((x+dx,y,dz),(r,)*3,G2 if dx else M["ar"],seg=20)
for i in range(70):
    x=random.choice((random.uniform(-16,-5),random.uniform(5,26))); y=random.uniform(1.4,4.2); cyl((x,y,0),(x,y,.22),.018,HO,seg=6); ell((x,y,.26),(.085,.085,.05),random.choice(FL),seg=10)
for i in range(11):
    c_=emp((-20+i*5+random.uniform(-1,1),random.uniform(13,24),random.uniform(6.5,14))); k=random.uniform(.8,1.3)
    for dx,dz,r in[(0,.25,.8),(-.8,0,.6),(.8,.02,.62),(-1.4,-.12,.4),(1.4,-.1,.42)]: ell((dx*k,0,dz*k),(r*k,r*k*.8,r*k*.85),NU,c_,seg=20)
# recorrido
V=4.0; X0=-10.
def bx(t):
    if t<2.9: return X0
    if t<9.5:
        u=t-2.9; return X0+(V*u*u/1.4 if u<.7 else V*(u-.35))
    u=t-9.5; X9=X0+V*6.25; u=min(u,4.4); return X9+3.6*(1-(1-u/4.4)**2)
XR=bx(8.2); XT=bx(8.75); XP=bx(14); GR=9.5
def bz(t):
    if t<8.2:
        z=0
        for a,d,h in((.25,.45,.18),(1.15,.4,.22),(4.35,.75,.75),(6.0,.85,1.05)):
            u=(t-a)/d
            if 0<u<1: z=h*4*u*(1-u)
        return z
    if t<8.75: return 1.3*(((bx(t)-XR)/(XT-XR))**1.5)
    if t<GR: u=(t-8.75)/(GR-8.75); return 1.3+2.2*(1-(1-u)**1.7)
    if t<13.9: u=(t-GR)/4.4; return 3.5+2.3*ss(u)+.16*sin((t-GR)*2.6)*min(1,u*6)
    if t<14.5: return bz(13.89)
    if t<15.25: return mix(bz(13.89),-1.1,((t-14.5)/.75)**2)
    if t<16.5: return mix(-1.1,-3.6,ss((t-15.25)/.18))
    u=t-16.5; return -1.0-2.6*math.exp(-9*u)*cos(11*u)+.10*abs(sin((t-17.2)*7))*w(t,17.2,19.3)
# conos, rampa, piscina
for k in(-1,0,1):
    x=bx(6.425)+k*.62; cyl((x,-.1,.03),(x,-.1,.62),.2,mat("con","FF7A1E",.4),r2=.05); cyl((x,-.1,.25),(x,-.1,.40),.155,WH,r2=.112); box((x,-.1,.04),(.48,.48,.07),M["con"],bev=.02)
me=bpy.data.meshes.new("ra"); n_=12; vs=[];fs=[]
for i in range(n_+1):
    u=i/n_; X=XR+.1+(XT-XR)*u; Z=1.3*u**1.5
    vs+=[(X,-.75,.02),(X,.75,.02),(X,-.75,Z+.02),(X,.75,Z+.02)]
for i in range(n_):
    a=4*i; fs+=[(a+2,a+3,a+7,a+6),(a,a+2,a+6,a+4),(a+1,a+5,a+7,a+3)]
a=4*n_; fs.append((a,a+1,a+3,a+2)); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("ra",me); sc.collection.objects.link(o); me.materials.append(mat("rampa","2FA8F0",.35))
for k in range(4): 
    u=.18+.22*k; X=XR+.1+(XT-XR)*u; box((X,0,1.3*u**1.5+.03),(.12,1.4,.05),M["y"],bev=.0,rot=(0,-math.atan(1.3*1.5*u**.5/(XT-XR)),0))
for i,c in enumerate(("FF5FA8","FFD23F","28B4F0")):
    bpy.ops.mesh.primitive_torus_add(location=(XP,-.2,.2+.33*i),major_radius=1.72,minor_radius=.22,major_segments=56,minor_segments=16); fin(bpy.context.object,mat("p"+c,c,.25))
random.seed(5); BM=[]
for c in("FF4F7B","28B4F0","FFD23F","7ED957","A66BFF","FF8A1E"):
    o=ell((0,0,-9),(.18,)*3,mat("b"+c,c,.3),seg=18); BM.append(o.data)
BO=[]
for lay in range(3):
    for i in range(13):
        for j in range(13):
            x=(i-6)*.29+.14*(lay%2); y=(j-6)*.29+.14*(lay%2)
            if x*x+y*y<1.5**2:
                o=bpy.data.objects.new("b",random.choice(BM)); sc.collection.objects.link(o); q=Vector((XP+x+random.uniform(-.05,.05),-.2+y+random.uniform(-.05,.05),.42+.24*lay+random.uniform(-.04,.04))); an=math.atan2(y,x)+random.uniform(-.4,.4); sp_=random.uniform(.5,2.3); BO.append((o,q,Vector((cos(an)*sp_,sin(an)*sp_*.7,random.uniform(3.5,7.5))) if lay==2 and random.random()<.85 else None))
# globo, cuerda, pájaro
GL=emp((0,0,0)); ell((0,0,0),(.52,.52,.63),mat("glo","FF2E4C",.12),GL,seg=48); cyl((0,0,-.72),(0,0,-.60),.09,M["glo"],GL,r2=.02); ell((-.19,-.40,.24),(.09,.04,.14),HL,GL,(.3,0,-.4),16)
CU=[]
for i in range(6): CU.append(cyl((0,0,-.5),(0,0,.5),.014,WH,seg=8))
def cuerda(a,b,s):
    P=[a.lerp(b,i/6)+Vector((sin(i*1.1+s)*.07*sin(pi*i/6),0,0)) for i in range(7)]
    for o,p,q in zip(CU,P,P[1:]):
        d=q-p; o.matrix_world=Matrix.LocRotScale((p+q)/2,d.to_track_quat('Z','Y'),(1,1,d.length*1.04))
TRZ=[]
for i in range(16): TRZ.append((ell((0,0,-9),(.11,.03,.08),M["glo"],seg=10),Vector((random.uniform(-3,3),random.uniform(-2,.5),random.uniform(-1,3.5)))))
PJ=emp((0,0,0)); AZ=mat("paj","2F6BFF",.4); ell((0,0,0),(.24,.20,.20),AZ,PJ,seg=28); ell((-.17,0,.17),(.165,.16,.16),AZ,PJ,seg=28); ell((-.02,-.08,-.05),(.17,.14,.14),M["cr"],PJ,seg=20); cyl((-.30,0,.16),(-.47,0,.14),.055,mat("pic","FFA21A",.4),PJ,r2=.004)
for s in(-1,1): ell((-.245,s*.10,.215),(.045,.035,.055),WH,PJ,seg=14); ell((-.278,s*.108,.215),(.022,.02,.032),BK,PJ,seg=12)
box((.27,0,.03),(.2,.13,.03),AZ,PJ,bev=.01)
ALA=[]
for s in(-1,1):
    a=emp((.02,s*.15,.06),PJ); ell((.02,s*.19,0),(.12,.21,.03),mat("ala","1746C4",.4),a,seg=18); ALA.append(a)
# estrellitas de esfuerzo / polvo
PO=[ell((0,0,-9),(.13,)*3,mat("pol","FFFFFF",.9),seg=12) for _ in range(14)]
BASE=[[c.location.copy() for c in e.children] for e in EYE]
def mano(i): return ARM[i].matrix_world@Vector((0,0,-.68))
import numpy as np
NF=int(DUR*FR); tr=np.array([[bx(f/FR),max(0,bz(f/FR))] for f in range(-24,NF+24)]); kr=np.hanning(17); kr/=kr.sum()
cx=np.convolve(tr[:,0],kr,'same')[24:-24]; cz=np.convolve(tr[:,1],kr,'same')[24:-24]
def pose(t):
    f=min(NF-1,int(round(t*FR))); x,z=bx(t),bz(t); e=env(t)
    run=w(t,3.0,8.6,.25); vol=w(t,8.8,14.3,.2); fall=w(t,14.5,15.3,.08); pit=1 if t>=15.4 else 0; osc=sin((t-GR)*2.6)
    yaw=mix(mix(.35,1.05,run),.45,vol) if t<14.45 else (.45*(1-ss((t-14.0)/.15)) if t<15.3 else .25*sin((t-16.6)*2.2)*w(t,16.8,19))
    yaw=yaw if t<14 or t>=15.3 else mix(.45,0,ss((t-14)/.15))
    if t<8.7 and t>8.2: ladeo=-.42
    else: ladeo=mix(.20*run,0,vol)
    R.location=(x,-.2*ss((t-14)/.5) if t<15.4 else -.2,z)
    ro=Euler((0,0,yaw)).to_matrix(); la=Euler((0,ladeo if t<8.75 else mix(-.42,.16*osc,ss((t-8.75)/.6)) if t<14.5 else 0,0)).to_matrix(); R.rotation_euler=(la@ro).to_euler()
    q=0
    for c in(.22,.72,1.12,1.58,4.33,5.12,5.98,6.88): q=max(q,.09*math.exp(-((t-c)/.06)**2))
    q-=.10*fall; B.scale=(1+q*.6,1+q*.6,1-q+.012*sin(t*6)); B.location=(0,0,.62-q*.25)
    susto=w(t,1.0,2.75)+w(t,13.95,15.35,.08); g=w(t,1.0,9.4)       # mira al globo
    N.rotation_euler=(-.26*g*(1-run*.35)+.04*sin(t*9)*run-.22*w(t,9.8,11.8)+.05*sin(t*5)*pit,.10*sin(t*2.6)*(1-susto)+.12*sin(t*8)*w(t,17.1,19.2),.10*sin(t*1.7)+.40*g*(1-run)-.0*vol+.35*w(t,12.3,13.8))
    setmouth(min(1.25,.30+.85*e+.75*w(t,1.0,2.7)*(1-.4*(e<.05))+.9*fall+.45*w(t,9.6,12)))
    b=min(abs(t-c) for c in(.55,3.1,5.4,7.4,10.7,12.5,14.18,16.95,18.7)); k=.08+.92*ss(b/.08); big=1+.16*min(1,susto)
    gx=.045*g+.05*w(t,12.3,13.9); gz=.07*g+.05*w(t,12.3,13.9)-.09*w(t,14.25,14.5,.06)
    for i,o in enumerate(EYE):
        o.scale=(big,1,max(k,.2)*big)
        for j,h in enumerate(o.children): h.hide_render=k<.3; h.location=BASE[i][j]+(Vector((gx,0,gz)) if j else Vector())
    for o in LID: o.hide_render=k>=.3
    for i,o in enumerate(EAR): o.rotation_euler[1]=(-1,1)[i]*(1.2+.12*sin(t*7)+.35*run*abs(sin(t*6))-.75*fall-.5*w(t,8.8,9.5))
    aire=0 if t>8.2 else min(1,z*3)
    for i,o in enumerate(LEG):
        s=(-1,1)[i]; patin=.75*sin(t*10.5+i*pi)*run*(1-aire); salto=(-.95 if i else .55)*aire*(t>4)
        fl=(.40*sin(t*3.4+i*1.5)-.15)*vol; o.rotation_euler=(patin+salto+fl+.9*sin(t*24+i*pi)*fall,0,s*.0)
        if 8.2<t<9.3: o.rotation_euler[0]=-.25*s*w(t,8.2,9.2)
    tail[0].rotation_euler=(-.5*run,0,.5*sin(t*8))
    # brazos: (adelante/arriba, abrir)
    L=[-.2,.40+.08*sin(t*3)]; D=[-.2,.40+.08*sin(t*3+1)]
    def a_(P,k,x_,y_): P[0]=mix(P[0],x_,k); P[1]=mix(P[1],y_,k)
    a_(D,1-ss((t-.95)/.12),-.5,2.35)                                                  # sostiene el globo
    k=w(t,1.0,2.7); a_(L,k,-.35,2.75+.06*sin(t*22)); a_(D,k,-.35,2.75+.06*sin(t*22+1))       # ¡oh, no!
    k=run*(1-.8*w(t,4.3,5.0)); a_(L,k,1.1*sin(t*10.5),.35); a_(D,k,1.1*sin(t*10.5+pi),.35)
    k=w(t,4.25,5.05,.12); a_(L,k,-2.6,.25); a_(D,k,-2.6,.25)                               # intenta agarrarlo
    k=w(t,5.95,6.9,.12); a_(L,k,0,1.9); a_(D,k,0,1.9)
    k=w(t,8.75,9.45,.15); a_(L,k,-2.2,.3); a_(D,k,-2.6,.2)
    k=ss((t-9.3)/.15)*(1-ss((t-13.95)/.12)); a_(D,k,-.15,2.95); a_(L,k*(1-w(t,10,11.9)),-.2,.9+.2*osc); a_(L,w(t,10,11.9),-.2,2.2+.35*sin(t*11))
    k=w(t,14.45,15.5,.08); a_(L,k,0,2.1+.8*sin(t*30)); a_(D,k,0,2.1+.8*sin(t*30+2))
    k=ss((t-16.6)/.2); a_(L,k,-.2,2.45+.3*sin(t*12)); a_(D,k,-.2,2.45+.3*sin(t*12+1.5))
    ARM[0].rotation_euler=(L[0],L[1],0); ARM[1].rotation_euler=(D[0],-D[1],0)
    bpy.context.view_layer.update(); h=mano(1)
    # globo
    en=h+Vector((.42+.05*sin(t*2.2),.05,1.85))
    lib=Vector((bx(t)+mix(.55,1.35,ss((t-2.4)/1)),.1,mix(3.6,4.75,ss((t-.95)/1.0))+.12*sin(t*3)+.75*w(t,4.5,5.2)+1.6*ss((t-8.2)/.7)+.55*bz(t)*(t<8.2)))
    if t<.95: g_=en
    elif t<9.2: g_=mix(BAL0,lib,ss((t-.95)/.8)) if t<1.75 else lib
    else: g_=mix(lib,en,ss((t-9.2)/.32))
    GL.location=g_; GL.rotation_euler=(0,.08*sin(t*2.7)-.18*run,0); vivo=t<13.9; 
    for o in GL.children: o.hide_render=not vivo
    pie=h if (t<.95 or t>=9.45) else g_+Vector((-.22*run+.08*sin(t*5),0,-1.85))
    cuerda(g_+Vector((0,0,-.7)),pie,t*4)
    for o in CU: o.hide_render=not vivo
    u=t-13.9; P0=BPOP
    for o,v in TRZ: o.location=P0+v*u*.9+Vector((0,0,-4.5*u*u)) if 0<u<1.2 else (0,0,-9); o.rotation_euler=(u*9,u*7,0)
    # pájaro: llega, pica, se asombra, y termina en la cabeza de Bouncy
    if t<13.6: q=ss((t-12.1)/1.2); pj=BPOP+Vector((mix(4.2,1.02,q),-.25,mix(1.5,.0,q)+.06*sin(t*9)))
    elif t<13.9: pj=BPOP+Vector((1.02-.5*ss((t-13.65)/.2),-.25,0))
    elif t<16.4: pj=BPOP+Vector((.62+.5*ss((t-13.9)/.2),-.25,.06*sin(t*9)))
    else: pj=Vector((0,0,0))
    PJ.rotation_euler=(0,0,.25)
    if t>=16.4:
        cab=N.matrix_world@Vector((0,0,1.62)); q=ss((t-16.9)/.7); pj=cab+Vector((mix(2.6,0,q),0,mix(3.2,.0,q)+.0)); PJ.rotation_euler=(0,0,.55)
    PJ.location=pj; vu=0 if t>17.6 else 1
    for i,a in enumerate(ALA): a.rotation_euler=((-1,1)[i]*(.9*sin(t*38) if vu else -1.15+.5*max(0,sin(t*14))),0,0)
    # pelotas
    u=t-15.27
    for o,q,v in BO:
        o.location=q
        if v and u>0:
            p=q+v*u+Vector((0,0,-4.9*u*u*1.5))
            if p.z<.15 and v.z-14.7*u<0:
                r_=math.hypot(p.x-XP,p.y+.2); p.z=.95 if r_<1.5 else .18
                tt=(v.z+math.sqrt(max(0,v.z**2+4*7.35*(q.z-p.z))))/14.7; p.x=q.x+v.x*tt; p.y=q.y+v.y*tt
            o.location=p
    # polvo de los patines
    for i,o in enumerate(PO):
        per=.55; age=((t+i*per/14)%per); t0=t-age; ok=3.0<t0<8.2 and bz(t0)<.02; s_=(.4+1.2*age/per)*(1-age/per); o.location=(bx(t0)-.35,-.1+.35*sin(i*2.4),.10+.5*age) if ok else (0,0,-9); o.scale=(s_,)*3
    # cámara
    X,Z=cx[f],cz[f]; sh=.10*math.exp(-6*max(0,t-15.27))*sin(t*70) if t>15.27 else 0
    y=mix(mix(-8.8,-10.3,ss((t-2.5)/1.0)),-9.6,ss((t-9.3)/1)); y=mix(y,-8.2,ss((t-16.2)/1.0)); off=mix(.25,.62,run)*(1-pit)-.55*w(t,8.05,8.95,.3)
    alt=mix(2.55,2.75,run)+.35*vol
    tgt.location=(X+off,0,mix(alt,2.05,ss((t-15.2)/.6))+Z*.96+sh); cam.location=(X+off+.35*sin(t*.5)-.5*run,y,2.2+Z*(.96-.10*vol)+sh)
pose_=pose
BAL0=Vector((0,0,0)); BPOP=Vector((0,0,-9)); pose_(.94); BAL0=GL.location.copy(); pose_(13.6); BPOP=GL.location.copy()
sc.render.threads_mode="FIXED"
def go(t,p): pose(t); sc.render.filepath=os.path.join(HERE,p); bpy.ops.render.render(write_still=True)
if ARGS[1]=="t":
    sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=396,704; sc.cycles.samples=6
    for t in map(float,ARGS[2:]): go(t,f"h_{t:05.2f}.png")
else:
    k,n=int(ARGS[1]),int(ARGS[2]); sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=576,1024; sc.cycles.samples=8; sc.render.image_settings.color_mode="RGB"
    for f in range(k,NF,n):
        if not os.path.exists(f"g/{f:04d}.png"): go(f/FR,f"g/{f:04d}.png")
