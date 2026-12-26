# motor comun de la semana:  python motor.py <capitulo> t 1.0,2.5   |   python motor.py <capitulo> <n> <m>
import sys,time,os; A_=sys.argv[1:]; CAP=A_[0]
exec(open("base.py").read()); exec(open("mundo_noche.py" if CAP in ("noche","s04","s08") else "mundo.py").read()); exec(open("props.py").read()); exec(open("props_serie.py").read()); (exec(open("props_serie2.py").read()) if CAP[0]=="s" and CAP[1:].isdigit() and int(CAP[1:])>10 else None); (exec(open("props_serie3.py").read()) if CAP[0]=="s" and CAP[1:].isdigit() and int(CAP[1:])>15 else None); (exec(open("props_serie4.py").read()) if CAP[0]=="s" and CAP[1:].isdigit() and int(CAP[1:])>20 else None); exec(open("tiempos.py").read()); D_=os.getcwd()
from mathutils import Matrix
FIJ=[ell((0,0,-90),(.05,.05,.05),MES,None,seg=6) for _ in range(26)]
lo=lambda x,a=0,b=1:max(a,min(b,x))
def ss(t,a,b): u=lo((t-a)/(b-a)); return u*u*(3-2*u)
def kf(t,ps):
    if t<=ps[0][0]: return ps[0][1]
    for (a,x),(b,y) in zip(ps,ps[1:]):
        if t<=b: return x+(y-x)*ss(t,a,b)
    return ps[-1][1]
def reb(t,f=3.2,k=3.6): return math.exp(-k*t)*sin(2*pi*f*t) if t>0 else 0      # rebote amortiguado
def ojo(t,o=0): u=(t+o)%3.1; return 1-max(0,1-abs(u-.12)/.11) if u<.24 else 1
def hab(q,t): return env(q,t)
def chispas(t,t0,l,n=26,v=2.2,g_=2.0,dur=1.0):
    rr=random.Random(int(t0*10)); u=t-t0
    for q in FIJ[:n]:
        a,b=rr.uniform(0,2*pi),rr.uniform(.4,1)
        if 0<=u<dur: q.location=(l[0]+cos(a)*b*v*u*(1-.4*u),l[1]-.3*b,l[2]+sin(a)*b*v*u+.6*v*u-g_*u*u); q.scale=(max(.01,1.3*(1-u/dur)),)*3
def estela(t,pos,n=16):
    for i,q in enumerate(FIJ[:n]): p=pos(t-.035*(i+1)); q.location=(p[0]+.10*sin(i*7+t*9),p[1]+.05,p[2]+.10*cos(i*5+t*8)); q.scale=(1.5*(1-i/n)+.1,)*3
def cama(l,m,f=42,tiembla=0,t=0): cam.location=(l[0]+tiembla*sin(t*61),l[1],l[2]+tiembla*sin(t*53+1)); tgt.location=m; c.lens=f
def cola(t,a=.25,f=1.2): CO.rotation_euler=(.12*sin(t*5*f),0,a*sin(t*2*pi*f))
FELIZ=dict(br=((-.3,1.0,0),(-.3,-1.0,0)),co=((-.35,1.5,0),(-.35,-1.5,0)))
def mano(t,s=1,f=2.4): return (-.25,-2.0-.15*sin(t*2*pi*f),0),(0,-.55*sin(t*2*pi*f)-.3,0)
def mezc(a,b,u): return tuple(tuple(x+(y-x)*u for x,y in zip(p_,q_)) for p_,q_ in zip(a,b))
REP=(((-.12,.28,0),(-.12,-.28,0)),((-.6,0,0),(-.6,0,0)))
def pose(t,ps):                                              # ps: [(t,(br,co))...]
    if t<=ps[0][0]: return ps[0][1]
    for (a,x),(b,y) in zip(ps,ps[1:]):
        if t<=b: u=ss(t,a,b); return mezc(x[0],y[0],u),mezc(x[1],y[1],u)
    return ps[-1][1]
FEL=(FELIZ["br"],FELIZ["co"]); SEN=(((-.12,.28,0),(-.5,-2.35,0)),((-.6,0,0),(-.1,0,0))); ARR=(((-.2,2.5,0),(-.2,-2.5,0)),((0,.3,0),(0,-.3,0))); CAR=(((-.9,.15,0),(-.9,-.15,0)),((-1.2,-.3,0),(-1.2,.3,0))); PEN=(((-.12,.28,0),(-.7,-.25,0)),((-.6,0,0),(-1.9,.55,0)))

HUM=[ell((0,0,-90),(.3,.3,.3),mat("humoB","FFFFFF",.9,em=.15),None,seg=16) for _ in range(14)]
BEB=(((-1.15,-.45,0),(-1.15,.45,0)),((-.25,0,0),(-.25,0,0))); DAR=((-1.35,-.35,0),(-1.35,.35,0)); APR=(((-.5,.75,0),(-.5,-.75,0)),((-.9,-.9,0),(-.9,.9,0)))
def limpia():
    for q in PEG+[GOR]: q.scale=(.01,)*3
    for q in MIG: q.location=(0,0,-90)
    for q in PROPS: q.location=(0,0,-80); q.rotation_euler=(0,0,0); q.scale=(1,1,1)
    N.scale=(1,1,1)
    for q in HOJ+HUM+FIJ+GOT: q.location=(0,0,-90)
    for e in INF: e.scale=(.01,)*3
    VAS.location=FAN.location=ARB.location=(0,0,-70); VAS.rotation_euler=FAN.rotation_euler=(0,0,0); FAN.scale=(1,1,1)
def salto(t,L):                                              # hipo: (altura, aplastado, sacudida, en el aire)
    z=sq=g=0; a=0
    for t0,h,D in L:
        u=t-t0
        if -.10<u<0: sq+=.10*ss(u,-.10,-.02)
        if 0<=u<D: k=u/D; z=4*h*k*(1-k); sq+=-.16*sin(pi*k); g=sin(pi*k); a=1
        if u>=D: sq+=(.10+.10*h)*reb(u-D,3,4)
    return z,sq,g,a
def girado(l,rz,v): return (l[0]+v[0]*cos(rz)-v[1]*sin(rz),l[1]+v[0]*sin(rz)+v[1]*cos(rz),l[2]+v[2])
def cr(P_,u):                                                # curva suave por puntos
    n=len(P_)-1; i=min(int(u*n),n-1); f=u*n-i; g=lambda k:P_[max(0,min(n,k))]; a,b_,c_,d_=g(i-1),g(i),g(i+1),g(i+2)
    return tuple(.5*(2*b_[j]+(c_[j]-a[j])*f+(2*a[j]-5*b_[j]+4*c_[j]-d_[j])*f*f+(3*b_[j]-a[j]-3*c_[j]+d_[j])*f**3) for j in range(len(P_[0])))
VUE=[(-1.2,1.0),(1.6,2.4),(3.3,3.2),(.2,3.7),(-3.3,2.8),(-1.8,1.3),(2.4,1.6),(1.2,3.2),(-1.2,2.7),(-1.2,0)]
def nubes(t):
    for i,(x,y,z,k) in enumerate(((-6,50,17,2.6),(12,52,21,3.2),(25,50,15,2.4))): NUB[i].location=(x+.25*t,y,z)
    SO.rotation_euler=(0,.05*sin(t*.9),0)
def mojado(t,x,y,z,n=6):                                     # gotas que caen del pelo de Copito
    for i,g in enumerate(GOT[24:24+n]): u=(t*1.1+i/n)%1; g.location=(x+.42*sin(i*2.4),y-.35+.1*cos(i*3),z+1.25-1.1*u*u); g.scale=(.75*(1-.3*u),)*3

def todo(t):                                                  # NOCHE: sin sol ni nubes blancas
    if CAP in ('noche','s04','s08'): limpia(); fondo(0); cola(t); SO.location=(0,0,-90); [setattr(q_,'location',(0,0,-90)) for q_ in NUB]; return hab('b',t),hab('c',t),.012*sin(t*2*pi*.55),ojo(t),ojo(t,1.3)
    return _todo(t)
def _todo(t):                                                  # valores que usa cada cuadro
    limpia(); nubes(t); fondo(0); cola(t)
    return hab("b",t),hab("c",t),.012*sin(t*2*pi*.55),ojo(t),ojo(t,1.3)
def _u(d_,k):                                                  # d* suma, lo demas reemplaza
    for q,v in k.items():
        if q=="dcab": d_["cab"]=tuple(a+b for a,b in zip(d_["cab"],v))
        elif q=="dorej": d_["orej"]=d_["orej"]+v if not isinstance(d_["orej"],tuple) else tuple(a+b for a,b in zip(d_["orej"],v))
        elif q=="dsq": d_["sq"]+=v
        else: d_[q]=v
    return d_
def bou(t,x=-1.2,y=0,z=0,rz=.34,p=FEL,hop=0,rie=0,sor=0,tri=0,anda=0,**k):
    h=hab("b",t); j=abs(sin(t*2*pi*1.5))*hop; o=sin(t*2*pi*2.5); ph=t*2*pi*1.5; a0,a1=p
    if anda: a0=((a0[0][0]-.6*sin(ph)*anda,a0[0][1],0),(a0[1][0]+.6*sin(ph)*anda,a0[1][1],0))
    d_=dict(boca=max(.20-.14*tri,.95*h,.75*rie*(.7+.3*o),.70*sor,.5*hop),ojos=.10 if rie>.4 else (1 if sor>.4 else ojo(t)),ris=.6*rie,cej=.4+1.0*sor-.0*tri+.9*tri,mira=(.10,.12),cab=(.07*h+.16*tri-.14*rie+.05*rie*o-.12*sor,.04*sin(t*1.7)+.08*sin(t*5)*rie,0),br=a0,co=a1,sq=.012*sin(t*2*pi*.55)+.09*(1-j)*hop*(hop>.5)+.05*o*rie,orej=-.3*j+.12*o*rie+.4*tri-.3*sor,pie=(.55*sin(ph)*anda+.25*j,-.55*sin(ph)*anda-.25*j),rod=(-.3*sin(ph)*anda,.3*sin(ph)*anda))
    bouncy(x,y,z+.36*j+.06*abs(o)*rie+.05*abs(sin(ph))*anda,rz=rz,**_u(d_,k))
def cop(t,x=1.5,y=.1,z=0,rz=-.48,hop=0,rie=0,sor=0,tri=0,anda=0,**k):
    h=hab("c",t); f=2.4 if anda else 1.6; j=abs(sin(t*2*pi*f+.5))*max(hop,anda); o=sin(t*2*pi*3); ph=t*2*pi*f
    d_=dict(boca=max(.12,.95*h,.65*rie*(.75+.25*o),.45*sor,.45*hop),feliz=1-1.6*tri-.9*sor*(1-tri),ojos=.12 if rie>.4 else (1 if sor>.4 else ojo(t,1.3)),ris=.6*rie,cab=(-.12+.05*h-.12*rie+.07*o*rie-.10*sor+.12*tri,.10*sin(t*6)*rie+.03*sin(t*1.9),0),orej=(-.3*j+.14*o*rie+.8*tri-.3*sor,)*2,br=((-.35-.5*rie,.4+1.6*j*hop,0),(-.35-.5*rie,-.4-1.6*j*hop,0)),sq=.012*sin(t*2*pi*.55+1)+.07*(1-j)*(hop>.5)+.05*o*rie,pi_=(.4*j,.4*j))
    copito(x,y,z+(.32*hop+.22*anda)*j+.08*abs(o)*rie,rz=rz,**_u(d_,k))
def pop(t,t0,l,v=2.4,dur=.9,s=1.0): chispas(t,t0,l,26,v,2.0,dur)
en=lambda t,a,b,r=.2:ss(t,a,a+r)*(1-ss(t,b,b+r))              # vale 1 entre a y b
def chis(t,x,y=0,z=0,rz=0,hop=0,rie=0,sor=0,**k):
    h=hab("d",t); j=abs(sin(t*2*pi*1.9))*hop; o=sin(t*2*pi*3); d_=dict(boca=max(.14,.95*h,.65*rie*(.75+.25*o),.45*sor,.5*hop),ojos=.12 if rie>.4 else ojo(t,.6),ris=.6*rie,cab=(-.05+.05*h-.10*rie+.06*o*rie,.05*sin(t*1.8)+.08*o*rie,0),orej=(.18*sin(t*5)*(.3+hop),)*2,br=((-.35-.3*rie,.4+1.5*j,0),(-.35-.3*rie,-.4-1.5*j,0)),alas=.35+.12*sin(t*3)+.8*j,col=.35*sin(t*4),sq=.012*sin(t*3.4))
    chispa(x,y,z+.28*j+.05*abs(o)*rie,rz=rz,**_u(d_,k))
def pregunta(t,t0,x=-1.2,**k):                                 # cierre de cada capitulo: Bouncy mira a camara
    u=ss(t,t0,t0+.4); return dict(rz=k.pop("rz",.34)*(1-u)+.02*u,mira=(.10*(1-u),.12*(1-u)+.02),dcab=(0,.10*sin(t*2)*u,0),**k)
exec(open(f"cap_{CAP}.py").read())
if __name__=="__main__":
    sc.render.threads_mode="FIXED"; sc.render.threads=2; HILO=A_[1]
    if HILO=="t":
        sc.cycles.samples=6; sc.render.resolution_x,sc.render.resolution_y=480,270
        for q in A_[2].split(","): q=float(q); cuadro(q); sc.render.filepath=f"{D_}/{os.environ['TD']}/{q:06.2f}.png"; bpy.ops.render.render(write_still=True)
    else:
        n,m=int(HILO),int(A_[2]); sc.cycles.samples=4; sc.cycles.use_adaptive_sampling=False; sc.render.resolution_x,sc.render.resolution_y=960,540; G_=f"g_{CAP}"; os.makedirs(G_,exist_ok=True)
        for m_ in bpy.data.materials:
            m_.cycles.emission_sampling='NONE'
            if m_.use_nodes and "Principled BSDF" in m_.node_tree.nodes: m_.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=0
        RG=os.environ.get("RANGOS")
        for k in range(int(DUR*24)):
            if RG:
                if k%m!=n or not any(int(q.split("-")[0])<=k<=int(q.split("-")[1]) for q in RG.split(",")): continue
            elif (k//12)%m!=n or os.path.exists(f"{G_}/{k:05d}.png"): continue
            t0=time.time(); cuadro(k/24); sc.render.filepath=f"{D_}/{G_}/tmp{n}.png"; bpy.ops.render.render(write_still=True); os.replace(f"{G_}/tmp{n}.png",f"{G_}/{k:05d}.png"); print(k,round(time.time()-t0,1),flush=True)
