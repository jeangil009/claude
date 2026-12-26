import sys,time,os; A_=sys.argv[:]
exec(open("base.py").read()); exec(open("mundo.py").read()); exec(open("tiempos.py").read()); D_=os.getcwd()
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
def cuadro(t):
    limpia(); N.scale=(1,1,1); nubes(t); fondo(0); hb,hc=hab("b",t),hab("c",t); resp=.012*sin(t*2*pi*.55); oj=ojo(t); oc=ojo(t,1.3); cola(t); nod=.07*hb
    bc=lambda m=.14:max(m,.95*hb); cc=lambda m=.12:max(m,.95*hc); hz,hs_,hg,ha=salto(t,HB); cz,cs_,cg,ca_=salto(t,HC); sus=1+.12*hg; X,XC=-1.2,1.5
    if t<E[2]:                                               # 1. llega patinando, saluda y le da hipo
        x=kf(t,[(.5,-8.2),(2.7,X)]); mv=ss(t,.5,.9)*(1-ss(t,2.2,2.75)); ph=t*2*pi*1.25; fr=reb(t-2.7); v1=ss(t,T["bh1"]+.55,T["bh1"]+.85)*(1-ss(t,T["c0"]+.2,T["c0"]+.6)); av=ss(t,T["b1"],T["b1"]+.3)
        pb=pose(t,[(2.7,REP),(2.95,SEN),(4.2,SEN),(4.6,FEL),(T["bh1"]-.05,FEL),(T["bh1"]+.12,ARR),(T["bh1"]+.45,ARR),(T["bh1"]+.8,REP),(T["b1"],REP),(T["b1"]+.35,APR),(T["bh2"]-.05,APR),(T["bh2"]+.12,ARR),(T["bh2"]+.5,ARR),(T["bh2"]+.9,FEL)]); br,co=pb
        if 2.95<t<4.2: b1,c1=mano(t); br=(br[0],b1); co=(co[0],c1)
        br=((br[0][0]*(1-mv)-.7*sin(ph)*mv,br[0][1],0),(br[1][0]*(1-mv)+.7*sin(ph)*mv,br[1][1],0))
        bouncy(x,0,hz+.05*mv*abs(sin(ph)),rz=.40+1.0*mv-.25*v1,cuerpo=(.20*mv-.12*fr,.05*sin(ph)*mv,0),boca=max(bc(.30),.8*ha),ojos=oj if not ha else 1,cej=.4+1.2*hg+.9*v1+.5*av,mira=(.10*(1-v1)+.0,.12*(1-v1)),cab=(nod-.22*hg+.10*(1-v1),.05*sin(t*1.7)+.10*av*sin(t*9),0),br=br,co=co,pie=(.55*sin(ph)*mv+.5*hg,-.55*sin(ph)*mv-.4*hg),rod=(-.3*sin(ph)*mv,.3*sin(ph)*mv),sq=resp+.10*fr+hs_,orej=.25*mv-.45*hg+.3*reb(t-T["bh1"]-.55)+.3*reb(t-T["bh2"]-.6))
        sa=ss(t,2.6,2.9)*(1-ss(t,4.6,5.0)); h=abs(sin(t*2*pi*1.4))*(sa+(t<2.6)*.6); as_=ss(t,T["bh1"]+.05,T["bh1"]+.2); de=ss(t,T["c0"],T["c0"]+.3); pr=ss(t,T["bh2"]+.05,T["bh2"]+.2)
        copito(XC,.1,.30*h+.22*max(0,reb(t-T["bh1"]-.08,2,5)),rz=-.55+.35*(1-ss(t,1.5,2.4))-.2,boca=max(cc(.35-.15*as_),.35*as_*(1-de)),feliz=1-.9*as_,ojos=oc if not as_ or t>T["bh1"]+1.6 else 1,cab=(-.12-.1*as_+.05*hc,.22*de*(1-ss(t,T["b1"]+1.5,T["b1"]+2)),0),orej=(-.35*as_*(1-de)+.25*h,-.35*as_*(1-de)+.25*h-.2*de),br=((-.6*h-.4*as_,.4+.5*as_,0),(-.6*h-.4*as_,-.4-.5*as_-1.2*sa*(.6+.4*sin(t*14)),0)),sq=resp+.09*(1-h)*(sa>0)+.10*reb(t-T["bh1"]-.4),pi_=(.5*h,.5*h))
        a=ss(t,.2,2.4); z=ss(t,T["b1"]-.2,T["b1"]+.4)*(1-ss(t,T["bh2"]-.3,T["bh2"])); cama((.15-.7*z,-9.4+2.6*z,2.0+.15*z),(.15-.7*z,4*(1-a),3.2*(1-a)+1.75*a+.35*z+.62*hz),39)
    elif t<E[3]:                                             # 2. toma agua ... y la escupe
        b0_,b1_=E["beb"],E["bebf"]; m0=E["moja"]; mo_=ss(t,m0+.15,m0+.4); beb=ss(t,b0_-.05,b0_+.15)*(1-ss(t,b1_,b1_+.2)); da=ss(t,T["c1"]-.15,T["c1"]+.15); pa=ss(t,b0_-.6,b0_-.1); fu=ss(t,b1_+.05,b1_+.35); lle=ss(t,b1_,b1_+.2)*(1-ss(t,m0,m0+.1))
        pb=pose(t,[(E[2],FEL),(b0_-.5,FEL),(b0_-.15,BEB),(b1_,BEB),(b1_+.3,FEL),(T["bh3"]-.05,FEL),(T["bh3"]+.1,ARR),(m0+.7,ARR),(m0+1.1,APR),(T["b3"]+1.2,APR),(E[3],REP)]); tr=8.5*pi*2*.35
        bouncy(X,0,hz,rz=.55,boca=(max(.02,.10*(1-beb)) if beb>.1 else (bc(.25) if t<m0 else max(bc(.15),.75*(1-ss(t,m0+.35,m0+.6))))),ancho=1-.45*beb-.3*(m0<t<m0+.4),ojos=oj*(1-.55*beb) if t<m0 else (1 if t<m0+1 else oj),ris=.5*beb,cej=.4+.8*mo_,mira=(.10,.16),cab=(nod+.10*beb-.12*fu*(1-mo_)-.15*hg+.12*mo_,.03*sin(t*18)*beb+.12*mo_*sin(t*2),0),br=pb[0],co=pb[1],sq=resp+hs_-.03*sin(t*18)*beb,orej=.06*sin(t*18)*beb-.4*hg+.35*mo_)
        l0=(XC-.62,-.38,.42); l1=girado((X,0,0),.55,(0,-.70,1.36)); k=pa; vl=tuple(p+(q-p)*k for p,q in zip(l0,l1)); 
        if t<b1_+.35: VAS.location=(vl[0],vl[1],vl[2]+.35*sin(pi*k)*(k<1)-1.6*fu*0); VAS.rotation_euler=(0,.05*sin(t*7)*(1-k),0); VAS.scale=(1.0*(1-fu)+.001,)*3; NIV.scale=(1,1,1-.96*ss(t,b0_+.1,b1_-.1))
        for i,e in enumerate(INF): e.scale=(max(.01,.55*max(beb*(.6+.4*sin(t*14)),0)*(t>b0_)),)*3
        if t>m0:                                             # chorro de agua
            b_=girado((X,0,1.95+hz*.6),.55,(0,-.95,.25))
            for i,g in enumerate(GOT[:24]):
                u=t-m0-.018*i; D=.42
                if 0<=u<D: k_=u/D; g.location=(b_[0]+(XC-.15-b_[0])*k_,b_[1]+(-.15-b_[1])*k_+.10*sin(i*5),b_[2]+(1.0-b_[2])*k_+.9*k_*(1-k_)+.13*sin(i*3)); g.scale=(1.5,)*3
                elif D<=u<D+.55: q=u-D; a=i*2.4; g.location=(XC-.15+1.5*cos(a)*q,-.35-.5*q,1.0+2.0*abs(sin(a))*q-4.2*q*q); g.scale=(1.2*(1-q/.55)+.05,)*3
            if t>m0+1.0: mojado(t,XC,.1,0)
        co_=.0 if mo_>0 else 1; copito(XC,.1,.10*abs(sin(t*2*pi*2.0))*lle*(t<T["bh3"]),rz=-.60+.45*mo_*(1-ss(t,T["b3"],T["b3"]+.5)),boca=cc(.35)*(1-mo_)+.10*mo_,feliz=1-1.7*mo_,ojos=(oc if t<m0 else (.05 if t<m0+.95 else .52*oc+.0)),cab=(-.12*(1-mo_)-.16*mo_*(1-ss(t,m0+.6,m0+.9)),.35*sin(t*26)*ss(t,m0+1.25,m0+1.35)*(1-ss(t,m0+1.75,m0+1.95)),0),orej=(.95*mo_,.95*mo_),br=((-1.30*da*(1-pa),.35-.65*da*(1-pa),0),(-1.30*da*(1-pa),-.35+.65*da*(1-pa),0)),sq=resp+.10*reb(t-m0-.45,3,4),rx=0)
        zz=ss(t,E[2],b0_)*(1-ss(t,b1_,T["bh3"])); zc_=ss(t,m0+.7,m0+1.2)*(1-ss(t,T["b3"]-.1,T["b3"]+.4)); cama((.15-.5*zz+.45*zc_,-8.9+1.6*zz+.9*zc_,1.95),(.15-.5*zz+.45*zc_,0,1.72+.25*zz-.05*zc_+.62*hz),40,.03*math.exp(-5*max(0,t-m0-.42)) if t>m0+.42 else 0,t)
    elif t<E[4]:                                             # 3. sin respirar: se infla y sale volando
        i0=E["inf"]; v0=E["vue"]; c0=E["cae"]; inf=kf(t,[(i0+.1,0),(i0+.55,.42),(i0+.75,.38),(i0+1.15,.72),(i0+1.35,.68),(i0+1.9,1)])*(1-ss(t,v0,c0-.3)); sube=kf(t,[(i0+1.0,0),(i0+2.9,1.0)]); u=lo((t-v0)/(c0-v0)); vu=v0<=t<c0; de=t>=c0; w=t-c0
        pb=pose(t,[(E[3],REP),(T["c2"]+1.2,FEL),(i0+.2,CAR),(i0+.9,(((-.3,1.5,0),(-.3,-1.5,0)),((0,.1,0),(0,-.1,0)))),(v0-.05,(((-.3,1.5,0),(-.3,-1.5,0)),((0,.1,0),(0,-.1,0)))),(v0+.15,ARR),(c0,ARR),(c0+.4,REP)])
        if vu: p=cr(VUE,u); gy=2*pi*3*ss(u,0,1); zc=1.5; bx,bz=p[0]-zc*sin(gy),max(0,p[1])+zc*(1-cos(gy)); by=.4*sin(u*pi)
        else: gy=0; bx,by,bz=X,0,(sube*(1+.06*sin(t*5)) if t<v0 else -.70*ss(w,0,.12))
        ma=de*(1-ss(t,E[4]-.5,E[4])); sit=ss(w,0,.15) if de else 0
        bouncy(bx,by,bz,rz=.32 if not vu else .2,ry=gy+.10*sin(t*3)*sube*(t<v0),boca=(bc(.25) if t<i0 else (.0 if t<v0 else (.42 if vu else bc(.18)))),ancho=1-.45*inf*(t<v0)-.45*vu,ojos=(oj if t<i0 else (1 if not de else .62)),cej=.4+1.0*inf+.5*vu,mira=((.10*(t<i0)),.12*(t<i0)) if not de else (.28*sin(t*9),.20*cos(t*9)),cab=(nod+.14*ma*cos(t*5),.24*ma*sin(t*5),0),br=pb[0],co=pb[1],pie=(-1.32*sit+.5*sin(t*19)*vu+.12*sin(t*6)*sube*(t<v0),-1.32*sit-.5*sin(t*19)*vu-.12*sin(t*6)*sube*(t<v0)),abre=.08+.26*sit,sq=resp*(1-inf)+.24*(reb(w) if de else 0),orej=-.35*inf+.6*sin(t*21)*vu+.35*(reb(w) if de else 0)+.35*ma)
        g_=inf+.03*sin(t*31)*inf*(t<v0); B.scale=(B.scale[0]*(1+.95*g_),B.scale[1]*(1+.95*g_),B.scale[2]*(1+.12*g_)); N.scale=(1.12/(1.12+.80*g_),1.12/(1.12+.80*g_),1/(1+.05*g_))
        for e in INF: e.scale=(max(.01,1.05*inf*(t<v0+.2)),)*3
        if vu or 0<=w<.5:
            for i,h in enumerate(HUM):
                q=u-.022*(i+1)
                if q>0 and u<1: p_=cr(VUE,q); s_=.9+1.1*i/14; h.location=(p_[0]+.1*sin(i*7),.5,max(.1,p_[1])+1.5+.1*cos(i*5)); h.scale=(s_*(1-i/14)+.02,)*3
        if de:
            chispas(t,c0,(X,-.7,.2),14,1.8,2.0,.7)
            for i,q in enumerate(FIJ[14:19]): a=t*4.2+i*2*pi/5; q.location=(X+.85*cos(a),-.05+.75*sin(a),3.02+.10*sin(t*5+i)); q.scale=(2.0*ma+.01,)*3; q.rotation_euler=(0,0,0)
        sg=ss(t,i0+1.0,i0+1.6); px=cr(VUE,u) if vu else (X,2.0*sube if t<v0 else 0); ag=ss(w,.0,.2) if de else 0
        copito(XC+.35,.1,.12*abs(sin(t*2*pi*1.6))*(t<i0),rz=-.55+(.55*ss(u,.05,.9)*0+ (.09*(px[0]-X) if vu else 0)),boca=max(cc(.3),.55*vu,.35*sg*(t<v0)),feliz=1-.9*(sg*(not de)),ojos=oc if not vu else 1,cab=(-.12-.40*sg*(t<v0)-(.10*px[1] if vu else 0)+.05*hc,(.05*(px[0]) if vu else 0),0),orej=(-.3*sg*(not de)+.3*vu*sin(t*17)+.35*ag,)*2,br=((-.3-.6*sg,.4+1.0*hc+.7*vu,0),(-.3-.6*sg,-.4-1.0*hc-.7*vu,0)),sq=resp+.08*reb(t-T["c2"],2.5,3))
        ab=ss(t,i0+1.4,v0-.1)*(1-ss(t,c0-.35,c0+.25)); ab2=ss(t,v0-.1,v0+.35)*(1-ss(t,c0-.35,c0+.25)); ce=ss(t,c0+.5,c0+1.1); cama((.25-.65*ce,-8.9-1.8*ab2+1.7*ce,1.95+.5*ab+.5*ab2),(.25-.65*ce,0,1.75+.80*ab+.55*ab2-.10*ce),40-4*ab-4*ab2,.07*math.exp(-6*w) if de else 0,t)
    elif t<E[5]:                                             # 4. el fantasmita y el ataque de risa
        va,fa,ll,h4,sb_,qu=E["va"],E["fan"],E["lleg"],T["bh4"],E["sab"],E["quita"]; uh=T["c4"]
        esc=t>va+1.0 and t<h4+.05; tie=ss(t,T["b5"]-.35,T["b5"]+.1)*(1-ss(t,h4-.1,h4+.05)); tap=sb_<=t<qu+.45; ri=ss(t,qu+.35,qu+.6); osc=sin(t*2*pi*2.6)
        pb=pose(t,[(E[4],REP),(va,REP),(va+.4,PEN),(uh-.1,PEN),(uh+.2,FEL),(T["b5"]-.2,FEL),(T["b5"]+.2,CAR),(h4-.05,CAR),(h4+.12,ARR),(sb_+.1,ARR),(sb_+.5,(((-1.2,.3,0),(-1.2,-.3,0)),((-.3,0,0),(-.3,0,0)))),(qu,(((-1.2,.3,0),(-1.2,-.3,0)),((-.3,0,0),(-.3,0,0)))),(qu+.4,FEL),(qu+.8,APR)])
        wb=ss(t,sb_+.2,sb_+.5)*(1-ss(t,qu,qu+.3)); xb=X+.30*sin((t-sb_)*4.6)*wb
        bouncy(xb,0,hz+.07*abs(osc)*ri,rz=.34+.30*tie+.45*sin((t-sb_)*3.1)*wb-.15*ri,boca=max(bc(.20+.2*tie),.85*ha,.75*ri*(.7+.3*osc)),ojos=(oj if not ha else 1) if ri<.3 else .10,ris=.55*tie+.6*ri,cej=.4+.9*hg+.4*tie,mira=(.10,.08) if t<va+1.1 or t>fa+.5 else (-.18,-.18),cab=(nod-.18*hg+.12*tie-.16*ri+.07*ri*osc,.12*tie*sin(t*3)+.10*ri*sin(t*7),0),br=pb[0],co=pb[1],pie=(.45*hg+.25*sin(t*9)*wb,-.4*hg-.25*sin(t*9)*wb),sq=resp+hs_+.05*osc*ri,orej=-.45*hg+.12*osc*ri+.3*reb(t-h4-.95))
        # Copito: idea, corre a buscar la sabana, vuelve de fantasma
        id_=ss(t,T["c3"],T["c3"]+.25); xc=XC+.1 if t<va else XC+.1+7.5*ss(t,va,va+1.0); cor=va<t<va+1.0; js=abs(sin((t-T["c3"])*2*pi*1.5))*(t<va)*(t>T["c3"]); hf=0 if not esc else .22*abs(sin((t-fa)*2*pi*1.55))*(t<ll)+.0
        rc_=ss(t,T["c5"],T["c5"]+.2); oc4=sin(t*2*pi*3)
        if not esc:
            xx=xc if t<h4 else 1.45; copito(xx,.1,.25*js+.35*abs(sin(t*2*pi*2.6))*cor+.10*abs(oc4)*rc_+.25*max(0,reb(t-h4,1.8,4))*(t>h4),rz=(-.55+2.0*ss(t,va-.05,va+.15)) if t<h4 else -.45,boca=max(cc(.3),.5*(h4<t<T["c5"]),.6*rc_*(.75+.25*oc4)),ojos=oc if not rc_ else .12,ris=.6*rc_,feliz=1 if t<h4 or rc_ else .1,cab=(-.12-.25*(h4<t<sb_)-.15*rc_+.08*oc4*rc_,.10*rc_*sin(t*6),0),orej=(-.3*js+.7*cor-.3*(h4<t<sb_)+.15*oc4*rc_,)*2,br=((-.4*id_,.4+1.9*js,0),(-.4-.8*rc_,-.4-1.9*js,0)) if t<va else (((-.9*sin(t*17)*cor-.8*rc_,.4,0),(.9*sin(t*17)*cor-1.35*rc_,-.4+.25*rc_,0))),pi_=(.9*sin(t*17)*cor,-.9*sin(t*17)*cor),sq=resp+.06*oc4*rc_)
        else: copito(0,0,-70)
        if fa-.1<t<h4+.02:                                   # sabana puesta
            xf=kf(t,[(fa,7.2),(ll,1.45)]); bu=ss(t,uh,uh+.10)*(1-ss(t,uh+.65,uh+.95)); s_=1+.22*bu; sh=.10*reb(t-uh-.9,2.5,3); FAN.location=(xf,.05-.25*bu,hf+.42*sin(pi*lo((t-uh)/.55))); FAN.rotation_euler=(.22*bu,.07*sin((t-fa)*2*pi*.78)*(t<ll)+.09*sin(t*3)*tie,-.55+.15*(t<ll)); FAN.scale=(s_*(1+sh),s_*(1+sh),s_*(1-sh)*(1+.05*sin(t*3)))
            for i,m in enumerate(MAN): m.location=((-1)**(1-i)*(.60+.06*bu),-.12-.18*bu,.80+.42*bu+.05*sin(t*17+i*3)*bu)
        elif h4+.02<=t<sb_:                                  # sale volando
            k=(t-h4-.02)/(sb_-h4-.02); p0=(1.45,.05,.0); p1=(X,-.03,1.30+0); z=p0[2]+(p1[2]-p0[2])*k+3.4*4*k*(1-k)*.62; s_=1+.5*k; ga=-2*pi*ss(k,0,1); zc=.8*s_; FAN.location=(p0[0]+(p1[0]-p0[0])*k-zc*sin(ga),-.9*sin(pi*k),z+.5*sin(pi*k)+zc*(1-cos(ga))); FAN.rotation_euler=(0,ga,-.5*(1-k)+.34*k); FAN.scale=(s_,s_+.45*k,s_*.98)
        elif tap:                                            # le cae encima a Bouncy
            k=ss(t,qu,qu+.45); sh=.16*reb(t-sb_,3,3.5); FAN.location=(xb+1.2*k,.05+1.6*k,1.28+hz+3.2*k-.35*sh); FAN.rotation_euler=(0,.10*sin((t-sb_)*4.6)*wb+1.2*k,.34+.45*sin((t-sb_)*3.1)*wb); FAN.scale=(1.5*(1+sh*.5)*(1-.7*k),1.95*(1+sh*.5)*(1-.7*k),1.47*(1-sh)*(1-.7*k))
        alt=ss(t,h4,h4+.3)*(1-ss(t,sb_-.2,sb_+.2)); zz=ss(t,T["b5"]-.4,T["b5"]+.2)*(1-ss(t,h4-.25,h4)); cama((.15-.0*zz,-8.9+1.3*zz-1.7*alt,1.95+.4*alt),(.15,0,1.75+.12*zz+1.15*alt),40-3*alt,.05*math.exp(-6*max(0,t-h4-.95)) if t>h4+.95 else 0,t)
    else:                                                    # 5. curado ... y ahora Copito
        fi=E["fie"]; c1,c2=T["ch1"],T["ch2"]; fe=ss(t,fi,fi+.2)*(1-ss(t,c1-.25,c1)); js=abs(sin((t-fi)*2*pi*1.45))*fe; so=ss(t,c1+.05,c1+.2)*(1-ss(t,T["b8"]+.1,T["b8"]+.4)); ri=ss(t,T["ch2"]+.55,T["ch2"]+.8); osc=sin(t*2*pi*2.4); lk=ss(t,c1+.55,c1+.75)*(1-ss(t,T["b8"]-.15,T["b8"]+.1))
        pb=pose(t,[(E[5],APR),(T["b7"],FEL),(T["b7"]+.5,FEL),(fi-.1,FEL),(fi+.15,ARR),(c1-.2,ARR),(c1+.1,FEL),(T["b8"],APR),(T["b8"]+.9,APR),(T["b8"]+1.1,(((-.35,.8,0),(-1.35,-.35,0)),((-.35,1.2,0),(-.15,0,0)))),(c2+.4,(((-.35,.8,0),(-1.35,-.35,0)),((-.35,1.2,0),(-.15,0,0)))),(c2+.8,APR)])
        bouncy(X+.1,0,.42*js+.07*abs(osc)*ri,rz=.32-.2*lk+.12*sin(t*4)*fe,boca=max(bc(.28),.7*fe,.75*ri*(.75+.25*osc)),ojos=oj if ri<.3 else .10,ris=.4*fe+.6*ri,cej=.5+.9*so,mira=(.12-.10*lk,.12*(1-lk)),cab=(nod-.10*fe-.14*ri+.06*osc*ri,.08*sin(t*5)*(fe+ri),0),br=pb[0],co=pb[1],pie=(.3*js,-.3*js),sq=resp+.09*(1-js)*fe+.05*osc*ri,orej=-.3*js+.12*osc*ri-.25*so)
        jc=abs(sin((t-fi)*2*pi*1.45+.6))*fe; rc_=ss(t,T["c7"],T["c7"]+.2)
        copito(XC-.1,.1,.42*jc+cz+.10*abs(osc)*rc_,rz=-.50+.40*lk,boca=max(cc(.32),.6*fe,.65*ca_,.6*rc_*(.75+.25*osc)),feliz=1-.9*ss(t,c1,c1+.15)*(1-rc_),ojos=(oc if rc_<.3 else .12) if not ca_ else 1,ris=.6*rc_,cab=(-.12-.2*cg-.12*rc_+.07*osc*rc_,.10*sin(t*6)*rc_,0),orej=(-.35*jc-.8*cg+.35*reb(t-c1-.6)+.35*reb(t-c2-.6)+.12*osc*rc_,)*2,br=((-.35,.4+2.0*jc+1.6*cg,0),(-.35,-.4-2.0*jc-1.6*cg,0)),sq=resp+.09*(1-jc)*fe+cs_+.05*osc*rc_,pi_=(.4*cg,.4*cg))
        if fe>0: chispas(t,fi+.1,(.15,-.4,2.4),26,3.4,1.2,1.3)
        zz=ss(t,E[5],T["b7"]+.3)*(1-ss(t,T["c6"]-.2,T["c6"]+.3)); z2=ss(t,c1-.1,c1+.4); cama((.15-.5*zz,-8.9+1.0*zz+.7*z2,1.95),(.15-.5*zz,0,1.86+.10*zz),40)
if __name__=="__main__":
    sc.render.threads_mode="FIXED"; sc.render.threads=2; HILO=A_[1]
    if HILO.startswith("t"):                                  # pruebas: t 1.0,2.5,...
        sc.cycles.samples=6; sc.render.resolution_x,sc.render.resolution_y=480,270
        for q in A_[2].split(","): q=float(q); cuadro(q); sc.render.filepath=f"{D_}/{os.environ.get("TD","t")}/{q:06.2f}.png"; bpy.ops.render.render(write_still=True)
    else:
        n,m,paso=int(HILO),int(A_[2]),1; sc.cycles.samples=4; sc.cycles.use_adaptive_sampling=False; sc.render.resolution_x,sc.render.resolution_y=960,540; os.makedirs("g",exist_ok=True)
        for m_ in bpy.data.materials:
            m_.cycles.emission_sampling='NONE'
            if m_.use_nodes and "Principled BSDF" in m_.node_tree.nodes: m_.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=0
        for k in range(int(DUR*24)):
            RG=os.environ.get("RANGOS")                      # RANGOS="a-b,c-d" rehace solo esos cuadros
            if RG:
                if k%m!=n or not any(int(q.split("-")[0])<=k<=int(q.split("-")[1]) for q in RG.split(",")): continue
            elif (k//12)%m!=n or os.path.exists(f"g/{k:05d}.png"): continue
            t0=time.time(); cuadro(k/24); sc.render.filepath=f"{D_}/g/tmp{n}.png"; bpy.ops.render.render(write_still=True); os.replace(f"g/tmp{n}.png",f"g/{k:05d}.png"); print(k,round(time.time()-t0,1),flush=True)
