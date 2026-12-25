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
def limpia():
    for q in(SUB,ARB,CO1): q.location=(0,0,-80); q.rotation_euler=(0,0,0); q.scale=(1,1,1)
    for q in HOJ+HUM+FIJ: q.location=(0,0,-90)
    for q in NUB: q.location=(0,0,-60)
    TAB.rotation_euler=(0,0,0); FL_.energy=0; FUE.scale=(.01,)*3; CR.parent=None; CR.scale=(1,1,1); R.scale=(1,1,1); SR_.parent=None; CO2.rotation_euler=(0,0,0); CO2.location=(0,0,0); L1.location=(13,58,25)
def cuadro(t):
    limpia(); hb,hs,hc=hab("b",t),hab("s",t),hab("c",t); resp=.012*sin(t*2*pi*.55); oj=ojo(t); oc=ojo(t,1.3); oe=ojo(t,2.1); cola(t)
    bc=lambda m=.14:max(m,.95*hb); cc=lambda m=.12:max(m,.95*hc); ec=lambda m=.12:max(m,.95*hs)
    nod=.07*hb
    if t<E[2]:                                               # 1. llega patinando y cae la estrella
        fondo(0); x=kf(t,[(.6,-8.2),(2.9,-1.35)]); mv=ss(t,.6,1)*(1-ss(t,2.4,2.95)); z_=.0; ph=t*2*pi*1.25; fr=reb(t-2.9)
        ca=E["cae"]; cy=lambda q:(kf(q,[(ca,-9),(ca+.95,1.9)])if q<ca+.95 else kf(q,[(ca+.95,1.9),(ca+1.95,1.35)]),-.35+max(0,ca+.95-q)*7,(12*(1-lo((q-ca)/.95))+.40) if q<ca+.95 else .40+abs(sin((q-ca-.95)*pi/.5))*1.15*math.exp(-1.9*(q-ca-.95))*(q<ca+1.95))
        se=ss(t,T["b0"]-.1,T["b0"]+.3); m=ss(t,ca+.8,ca+1.1); pb=pose(t,[(T["b0"]-.15,REP),(T["b0"]+.25,SEN),(ca+.7,SEN),(ca+1.05,FEL),(T["b1"],FEL),(T["b1"]+.4,REP)])
        bw=((-.7*sin(ph)*mv+pb[0][0][0]*(1-mv),.35+pb[0][0][1]*(1-mv)-.35*(1-mv),0),(.7*sin(ph)*mv+pb[0][1][0]*(1-mv),-.35*mv+pb[0][1][1]*(1-mv),0))
        bouncy(x,.2,.05*mv*abs(sin(ph)),rz=.35+1.05*mv+.15*m,rx=0,ry=0,cuerpo=(.20*mv-.12*fr,.05*sin(ph)*mv,0),boca=bc(.35),ojos=oj,cej=.9*se+.4,mira=(.05-.25*se*(1-m)+.15*m,-.28*se*(1-m)+.22*m),cab=(-.32*se*(1-m)+.20*m+nod-.1*mv,.05*sin(t*1.7),.1*m),br=bw,co=pb[1],pie=(.55*sin(ph)*mv,-.55*sin(ph)*mv),rod=(-.3*sin(ph)*mv,.3*sin(ph)*mv),sq=resp+.10*reb(t-2.9)+.08*reb(t-ca-.98),orej=.25*mv+.2*reb(t-2.9))
        xc=kf(t,[(1.0,-10.2),(3.15,.15)]); mc=1-ss(t,2.8,3.15); h=abs(sin(t*2*pi*1.6))*mc; copito(xc,.55,.42*h+.25*abs(reb(t-ca-1.0,2)),rz=1.2*mc+.25,boca=cc(.35),ojos=oc,cab=(-.35*se*(1-m)+.1*m,0,0),orej=(.35*h-.2*mc,.35*h-.2*mc),sq=.10*(1-h)*mc+resp,br=((-.6*h,.4,0),(-.6*h,-.4,0)),pi_=(.6*h,.6*h))
        if t>=ca:
            p=cy(t); u=t-ca-.95; lucero(*p,ry=(t-ca)*7 if u<0 else 6.283*ss(t,ca+.95,ca+1.7),boca=.5 if u<1 else .15,feliz=-1,s=1.0,sq=.25*reb(u) if u>0 else 0,llora=(t*.7)%1 if u>1.2 else -1,luz=70 if u<0 else 24)
            if u<0: estela(t,cy)
            else: chispas(t,ca+.95,(1.9,-.35,.4))
        else: lucero(0,0,-70)
        a=ss(t,.2,2.6); cama((0,-9.6,2.0-.2*a),(0,8*(1-a),7.5*(1-a)+1.55*a),36+4*ss(t,ca+1.1,E[2]),.07*math.exp(-6*max(0,t-ca-.95)) if t>ca+.95 else 0,t)
    elif t<E[3]:                                             # 2. consuela a la estrella
        fondo(0); a=E[2]; al=ss(t,T["b3"]+.9,T["b3"]+1.3); fe=ss(t,T["s1"],T["s1"]+.3); pb=pose(t,[(a,REP),(T["b2"],PEN),(T["s0"],PEN),(T["b3"],CAR),(T["b3"]+.9,CAR),(T["b3"]+1.3,FEL)])
        tr=1-al; bouncy(-1.0,.1,-.0,rz=.62,cuerpo=(.22*tr,0,0),boca=bc(.12+.2*al),ojos=oj,cej=.9-.3*al,mira=(.12,.25),cab=(.22*tr+nod,.12*sin(t*1.1),.12),br=pb[0],co=pb[1],pie=(-.22*tr,-.22*tr),rod=(.22*tr,.22*tr),sq=.06*tr+resp+.08*reb(t-T["b3"]-1.0),ris=.5*al)
        copito(1.75,.35,.22*abs(sin(t*2*pi*1.5))*al,rz=-.62,boca=cc(.12+.3*al),feliz=-.4+1.4*al,ojos=oc,cab=(.22*tr,-.12*tr,0),orej=(.5*tr,.5*tr),br=((-.8*tr-.2,.3+1.6*al,0),(-.8*tr-.2,-.3-1.6*al,0)),sq=resp)
        sa=abs(sin((t-T["s1"])*2*pi*1.25))*fe; lucero(.45,-.75,.42+.05*sin(t*3)*(1-fe)+.55*sa,rz=-.12+.1*sin(t*2),ry=.10*sin(t*2.2)+.0,rx=-.18,boca=ec(.12+.3*fe),feliz=-1+2*fe,ojos=oe,llora=(t*.55)%1 if t<T["b3"]+1 else -1,sq=.10*(1-sa)*fe+.02*sin(t*5),luz=20+18*fe,s=1.15,ris=.6*fe)
        z=ss(t,T["s0"]-.2,T["s0"]+.3)*(1-ss(t,T["b3"]-.1,T["b3"]+.35)); cama((.25+.15*z,-8.6+4.2*z,1.75-.65*z),(.25+.15*z,0,1.72-.95*z),40+4*ss(t,a,E[3]))
    elif t<E[4]:                                             # 3. intento 1: saltar
        fondo(0); s0=E["salto"]; u=t-s0; agd=.24*ss(t,s0-.45,s0-.08)*(u<0); W=T["b4"]; cu=0 if u>0 else .06*abs(sin((t-W)*pi*2.0))*(t>W)
        zj=0 if u<0 else (5.2*u-4.6*u*u if u<1.13 else 0); caido=ss(u,.95,1.18); sit=caido*(1-0); z=max(zj,0)*(u<1.13)-.70*caido
        pb=pose(t,[(E[3],FEL),(s0-.5,FEL),(s0-.1,REP),(s0+.15,ARR),(s0+.8,ARR),(s0+1.15,FEL),(s0+1.8,REP),(T["b5"],REP),(T["b5"]+.4,SEN)]); ma=1.3*(u>1.2)*max(0,1-(u-1.2)/1.7)
        bouncy(-.6,0,z,rz=.12+.1*sin(t*1.2),boca=max(bc(.3),.8*(0<u<1.2)),ojos=oj if u<1 else oj*(1-.0),cej=.8,mira=(.25*sin(t*13)*ma*.6,-.25*(u>0)*(1-caido)+.2*cos(t*13)*ma*.6-.25*ss(t,T["b5"],T["b5"]+.4)),cab=(-.25*(0<u<.9)+.12*ma*cos(t*7)-.25*ss(t,T["b5"],T["b5"]+.4)+nod,.22*ma*sin(t*7),0),br=pb[0],co=pb[1],pie=(-1.32*caido-.4*(0<u<.9)*sin(u*9),-1.32*caido+.4*(0<u<.9)*sin(u*9)),abre=.08+.26*caido,sq=agd+cu+resp+.22*reb(u-1.13),orej=-.35*(0<u<.55)+.45*(.55<u<1.13)+.3*reb(u-1.15))
        la=u-1.13; copito(1.55,.25,.10*abs(sin(t*2*pi*3))*(hc>.02),rz=-.35,boca=cc(.3),ojos=oc if not T["c0"]<t<T["b5"] else .12,ris=.2*(T["c0"]<t<T["b5"]),cab=(-.3*(0<u<1)+.12*sin(t*20)*hc+.10*ss(la,0,.2),0,0),orej=(.2*sin(t*18)*hc+.4*ss(la,0,.15),-.2*sin(t*18)*hc+.4*ss(la,0,.15)),br=((-1.2*(t>T["c0"]),.35,0),(-1.2*(t>T["c0"]),-.35,0)),sq=resp+.12*reb(la-.12)+.05*hc)
        if u<0: ez=3.32-1.0*agd-.5*cu; ex=-.6; ey=-.25
        elif la<.10: k=lo(u/1.23); ex=-.6+2.15*k; ez=3.3+(1.75-3.3)*k+8.4*k*(1-k); ey=-.25+.4*k
        else: ex,ey,ez=1.55,-.12,2.0+.14*abs(sin(t*2*pi*3))*(hc>.02)
        lucero(ex,ey,ez,ry=6.283*ss(u,.15,1.1),boca=max(ec(.3),.7*(0<u<1.2)),ojos=oe,s=.95 if la<.1 else .85,sq=.2*reb(la-.10),luz=26)
        if u>1.13: chispas(t,s0+1.13,(-.6,-.6,.1),14,1.6,2.4,.6)
        zz=ss(u,0,.5)*(1-ss(u,.7,1.2)); cama((.3,-9.2,1.9+.7*zz),(.3,0,1.75+1.0*zz-.25*ss(u,1.1,1.6)),40,.05*math.exp(-7*max(0,u-1.13)) if u>1.13 else 0,t)
    elif t<E[5]:                                             # 4. intento 2: sube y baja
        fondo(0); p=E["pum"]; u=t-p; SUB.location=(-1.6,0,0); ARB.location=(4.35,.5,0); inc=-.21 if u<0 else -.21+.42*ss(u,0,.09); TAB.rotation_euler=(0,inc+.03*reb(u-.1),0)
        al=.46+1.62*sin(-inc if 0 else inc)+.12
        zi=.46+sin(inc)*1.55+.13; zd=.46-sin(inc)*1.55+.13          # extremo izquierdo sube con inc>0
        cj=T["b6"]+d["b6"]-.15; v=t-cj; vj=p-cj                       # Copito salta en vj
        if v<0: cx,cz,ch=1.15,0,0
        elif u<0: k=v/vj; cx=1.15-1.2*k+0; cz=zd*k+9.0*k*(1-k)*.75; ch=1
        else: cx,cz,ch=-.05,zd,0
        copito(cx,0,cz,rz=-.75 if u<0 else -.3+.8*ss(u,.2,.6),boca=max(cc(.3),.7*ch),ojos=oc,cab=(-.35*(0<u<1),0,0),orej=(-.6*ch+.5*reb(u),-.6*ch+.5*reb(u)),br=((-.4,.4+1.9*ch+1.2*(u>1.6),0),(-.4,-.4-1.9*ch-1.2*(u>1.6),0)),sq=.18*ss(v,-.35,-.05)*(v<0)+.25*reb(u)+resp,pi_=(.4*ch,.4*ch),ris=.8*(u>1.6))
        k=lo(u/1.5); dentro=u>=1.5; pp=ss(u,2.05,2.35); tb=T["b7"]
        if u<0: bx,by,bz,gy=-3.12,0,zi,0
        elif not dentro: bx=-3.12+7.5*k; by=.4*k; bz=zi+(.2-zi)*k+15.5*k*(1-k); gy=6.283*ss(k,.1,.95)
        else: bx,by,bz,gy=4.35,.72,-1.95+1.0*pp+.12*reb(u-2.35),0
        # el giro es alrededor del cuerpo
        zc=1.5; ox=-zc*sin(gy); oz=zc*(1-cos(gy)); pb=pose(t,[(E[4],REP),(T["b6"],FEL),(p-.1,FEL),(p+.1,ARR),(p+1.5,ARR),(p+2.0,REP),(p+2.4,FEL)])
        bouncy(bx+ox*(0<=u<1.5),by,bz+oz*(0<=u<1.5),rz=.55 if u<1.5 else -.25,ry=gy if 0<=u<1.5 else 0,boca=max(bc(.3),.9*(0<u<1.5)),ojos=oj,cej=1 if u>0 else .6,ris=.7*(t>tb),cab=(nod-.1*(u<0),.14*sin(t*5)*(t>tb),0),mira=(.12,0) if u<0 else (.25*sin(t*13)*(1-ss(u,2.5,3.1))*dentro,0),br=pb[0],co=pb[1],pie=(.5*sin(t*17)*(0<u<1.5),-.5*sin(t*17)*(0<u<1.5)),sq=resp+.06*reb(u-2.35),orej=.3*sin(t*15)*(0<u<1.5)+.3*reb(u-2.35))
        if u<0: lucero(-3.12+.05,-.62,zi+1.62,ry=.08*sin(t*4),boca=ec(.35),ojos=oe,s=.85,ris=.4)
        elif not dentro: k2=lo(u/1.9); lucero(bx+1.0+.3*sin(t*3),by-.7,bz+3.1+.4*sin(k*pi),ry=-gy,boca=.8,s=.85,luz=40)
        else: lucero(4.35+.15*sin(t*2),-.25,kf(u,[(1.5,3.2),(2.4,2.72)])+.05*sin(t*4),boca=ec(.4),ojos=oe,s=.8,ris=.6)
        if dentro:
            sh=reb(u-1.5,5,3); ARB.scale=(1+.10*sh,1+.1*sh,1-.16*sh); rr=random.Random(3); w_=u-1.5
            for h in HOJ:
                a=rr.uniform(.3,2.8); vv=rr.uniform(2,4); zq=.9+vv*sin(a)*w_-3.0*w_*w_*.55
                if zq>0: h.location=(4.35+vv*cos(a)*w_*.7,-.3-rr.random()*.4,zq); h.rotation_euler=(w_*6+a,w_*5,a)
            if u>2.35: 
                for h,(dx,dz) in zip(HOJ[:3],((-.25,3.05),(.32,2.95),(.05,3.18))): h.location=(4.35+dx,.25,dz-1.95+1.0*pp-.0+.95-.0); h.scale=(1.3,)*3
        cx_=kf(u,[(-9,-1.4),(0,-1.4),(1.4,2.6),(2.2,3.3)]) if u>-9 else -1.4; alt=ss(u,-.15,.32)*(1-ss(u,.95,1.6)); cer=ss(u,1.9,2.5); cama((cx_,-10.2+3.0*cer-2.2*alt,2.0+1.6*alt),(cx_,0,1.75+2.3*alt+.05*cer),40-6*alt)
    elif t<E[6]:                                             # 5. idea y construccion
        fondo(0); n=E["nube"]; u=t-n; ide=T["b8"]; al=ss(t,ide-.1,ide+.2)
        pb=pose(t,[(E[5],PEN),(ide-.1,PEN),(ide+.2,SEN),(ide+.9,SEN),(ide+1.2,FEL)]); tap=0<u<2.45
        if not tap:
            jj=abs(sin((t-ide-.9)*2*pi*1.3))*.28*(t>ide+.9)*(u<0); xb=-2.9 if u>0 else -.9
            bouncy(xb,-.2 if u<0 else -.7,jj+.22*abs(reb(u-2.5,1.6,2))*(u>0),rz=.25 if u<0 else .75,boca=bc(.2+.4*al),ojos=oj,cej=1.0*al+.3,mira=(-.18,-.22) if al<.5 else (.05,.05),cab=(nod-.12*(1-al),.16*(1-al),0),br=pb[0] if u<0 else FEL[0],co=pb[1] if u<0 else FEL[1],sq=resp+.14*reb(t-ide)+.08*(1-jj/.28)*(t>ide+.9)*(u<0),orej=-.25*al*reb(t-ide,2),ris=.5*(t>ide+1))
            js=abs(sin((t-T["c1"])*2*pi*1.7))*(t>T["c1"]); copito(1.25 if u<0 else 3.0,-.3 if u<0 else -.8,.35*js,rz=-.35 if u<0 else -.8,boca=cc(.35),ojos=oc,orej=(-.4*js,-.4*js),br=((-.3,.4+2.0*js,0),(-.3,-.4-2.0*js,0)),sq=resp+.09*(1-js)*(t>T["c1"]),ris=.7*js,cab=(-.12,0,0)); lucero(.35 if u<0 else 1.5,-.8 if u<0 else -1.2,1.55+.10*sin(t*4) if u<0 else .75+.35*abs(sin(t*5)),ry=.15*sin(t*3),boca=ec(.4+.3*al),ojos=oe,s=.9,ris=.6*al)
            if al and t<ide+.9: chispas(t,ide,(-.9,-.2,3.5),14,1.7,1.2,.8)
        else: bouncy(0,0,-70); copito(0,0,-70); lucero(0,0,-70)
        if 0<u<3.2:                                          # nube de trabajo que tapa todo y revela el cohete
            cr=ss(u,0,.35)*(1-ss(u,2.25,2.75)); rr=random.Random(4)
            for i,h in enumerate(HUM):
                a=rr.uniform(0,2*pi); q=rr.uniform(.2,1); ex=1+1.0*ss(u,2.2,3.0); w=cr*(rr.uniform(.8,1.25)+.10*sin(t*17+i))
                if w>.02: h.location=(.1+2.6*q*cos(a+.35*sin(t*6+i))*ex,-1.0-.5*rr.random(),1.45+1.25*q*sin(a+.35*sin(t*6+i))*ex); h.scale=(w,)*3
            if tap:                                          # asoman cabezas, cola y orejas
                k=int(u/.42)%5; f_=sin((u%.42)/.42*pi)
                if k==0: bouncy(-1.8,-1.2,.7+1.1*f_-.4,rz=.2,ry=-.45,boca=.8,cej=1,**{"br":ARR[0],"co":ARR[1]})
                if k==1: copito(1.9,-1.9,1.1+.9*f_,rz=-.1,ry=.35,boca=.8)
                if k==2: lucero(.2,-1.9,2.3+.9*f_,ry=.4,boca=.8)
                if k==3: bouncy(1.6,-1.2,.7+1.1*f_-.4,rz=-.2,ry=.45,boca=.6,cej=1,**{"br":ARR[0],"co":ARR[1]})
                if k==4: copito(-1.8,-1.9,1.0+.9*f_,rz=.1,ry=-.35,boca=.8)
                chispas(t,n+.42*k+2.1*int(u/2.1),(0,-2.0,1.9),20,3.4,1.5,.42)
        if u>1.9: g_=1+.18*reb(u-2.45,2.4,3); CO1.location=(.1,1.6,1.15); CO1.scale=(g_,g_,2-g_); CO1.rotation_euler=(0,-.16,0)
        zz=ss(u,-.1,.5); cama((.1,-9.0-.9*zz,1.9),(.1,0,1.85-.1*zz),40)
    elif t<E["nubes"]:                                       # 6. despegue
        fondo(0); q0=E["des"]; u=t-q0; W=T["b10"]; pre=ss(t,W,W+.2)*(u<0); vib=.018*pre+.03*(0<u<.5); k=max(0,u); x=.0+4.2*k*k*.62; zc=1.25+3.4*k*k*.62; CO1.location=(x,.3,zc+vib*sin(t*70)); CO1.rotation_euler=(0,-.16-.42*ss(u,0,.7)-.05*pre,0)
        sal=ss(t,E[6],E[6]+.45); pb=pose(t,[(E[6],REP),(T["b9"]-.1,REP),(T["b9"]+.2,ARR),(T["b9"]+.9,ARR),(W,FEL),(q0,FEL),(q0+.2,ARR)])
        bouncy(.62,0,.12-.6*(1-sal)+.08*reb(t-E[6]-.4),rz=.5,p=CO2,sin_piernas=True,boca=max(bc(.25),.85*(u>0)),ojos=oj,cej=.7,br=pb[0],co=pb[1],cab=(nod-.15*(u>0)+.03*sin(t*60)*pre,.05*sin(t*2),0),sq=resp,orej=.45*(u>.1)+.05*sin(t*40)*(pre+(u>0)),ris=.4)
        CR.parent=CO2; copito(-.98,0,.16-.5*(1-sal),rz=.45,boca=max(cc(.3),.8*(u>0)),ojos=oc,cab=(-.1,0,0),orej=(.7*(u>.1)+.1*sin(t*40)*pre,)*2,br=((-.5,1.4+.5*(u>0),0),(-.5,-1.4-.5*(u>0),0)))
        SR_.parent=CO2; lucero(1.72,-.35,1.12+.03*sin(t*5),ry=.15,boca=max(ec(.35),.8*(u>0)),ojos=oe,s=.8,ris=.5)
        FUE.scale=(.01+.45*pre*(.8+.2*sin(t*50)) if u<0 else 1.0+.18*sin(t*47),)*3; FL_.energy=60*pre if u<0 else 420
        for i,h in enumerate(HUM):
            a=(t*1.4+i/len(HUM))%1; tt=t-a/1.4
            if tt>W: 
                e_=tt-q0; k_=max(0,e_); ox=0+4.2*k_*k_*.62-2.6*cos(.3); oz=max(.2,1.25+3.4*k_*k_*.62-.9); s_=(.25+.75*a)*(1-a**3)*(.55 if e_<0 else 1.1); h.location=(ox-1.3*a+.3*sin(i*9),.2+.5*cos(i*5),oz*(1-.5*a)+.25*a+.2*sin(i*4)); h.scale=(max(.01,s_),)*3
        f_=ss(u,.1,1.6); L1.location=(-17,58,26); cama((.2+1.0*f_,-10.6-1.0*f_,1.9),(.2+2.2*f_,0,2.2+2.9*f_),38-4*f_,.03*(0<u<1.2)+.010*pre,t)
    elif t<E[8]:                                             # 7. nubes, espacio y Luna
        nb=t<E[7]; f=lo((t-E["nubes"])/(E[7]-E["nubes"])); fondo(ss(f,.45,.9) if nb else 1); u=t-E[7]; lu=E["luna"]; m=ss(t,lu-.3,lu+1.0)
        if nb:
            for o in COL: o.hide_render=True
            for o in ESP: o.hide_render=f<.62
        cx=EX-4.5 if nb else EX-4.5+1.15*u; cz=0+.18*sin(t*1.9); CO1.location=(cx,0,cz); CO1.rotation_euler=(0,-.34+.10*sin(t*1.5)+.14*ss(t,E["nubes"]+1.8,E[7]+1),0); CO2.rotation_euler=(.06*sin(t*1.3),0,0)
        pb=pose(t,[(E["nubes"],ARR),(T["b11"]+1.0,ARR),(T["b11"]+1.6,FEL),(T["b12"]-.2,FEL),(T["b12"],(((-.3,1.0,0),(-.25,-2.0,0)),((-.35,1.5,0),(0,-.3,0))))]); br,co=pb
        if t>T["b12"]: b1,c1=mano(t); br=(br[0],b1); co=(co[0],c1)
        bouncy(.62,0,.12,rz=.42+.25*m,p=CO2,sin_piernas=True,boca=max(bc(.35),.55*nb),ojos=oj,cej=.9,br=br,co=co,cab=(nod-.10-.12*m,.07*sin(t*1.8),.0),mira=(.1+.1*m,-.12),sq=resp,orej=(.40+.06*sin(t*22))*(1-.7*ss(t,E[7],E[7]+1)),ris=.45)
        CR.parent=CO2; copito(-.98,0,.16+.04*sin(t*3),rz=.45+.2*m,boca=cc(.45),ojos=oc,cab=(-.18,0,0),orej=((.55+.08*sin(t*20))*(1-.6*ss(t,E[7],E[7]+1)),)*2,br=((-.5,1.7+.3*sin(t*5),0),(-.5,-1.7+.3*sin(t*5+1),0)),ris=.4)
        SR_.parent=CO2; lucero(1.72,-.35,1.15+.05*sin(t*4),ry=.15+.1*sin(t*2),boca=ec(.45),ojos=oe,s=.8,ris=.5,luz=30); FUE.scale=(.85+.12*sin(t*47),)*3; FL_.energy=200
        if nb:
            for i,q in enumerate(NUB):
                a=((t-E["nubes"])*.95+i*.37)%1.0; vis=(t-E["nubes"])*.95+i*.37
                if vis<2.35: q.location=(cx+9-18*a+(i%3)*.6,(-2.6 if i%3==0 else 5+i),4.8-9.6*a+((i*2.3)%5)-2.5); q.scale=(1.0+.25*(i%2),)*3
        LOJ_=1-.98*max(0,1-abs(t-T["b12"]-d["b12"]-.55)/.28); hl=lo(1-abs(t-T["b12"]-d["b12"]-.7)/.8); LBO(.25+.4*hl); LE.location=(EX+9,16,4.2+.12*sin(t*1.2)); LE.rotation_euler=(0,.05*sin(t*1.5),-.28)
        for i,(_,a_,b_) in enumerate(LOJ): w_=LOJ_ if i==1 else 1; a_.rotation_euler=(-(.98*w_-.12),0,0); b_.rotation_euler=(1.15*w_-.35,0,0)
        cama((cx+.9+2.0*m,-11.4-.2*m,1.7),(cx+.9+2.0*m,0,1.75-.05*m),40-3*m,.012*nb,t)
    elif t<E[9]:                                             # 8. la familia
        fondo(1); m=T["s2"]; ab=E["abr"]; ad=E["adi"]; u=t-m; vu=ss(t,m-.1,ab)
        cx=FX-6.6+.9*ss(t,E[8],E[8]+2)+(-7*ss(t,T["c2"]+.4,E[9]+1.5)); CO1.location=(cx,0,.2+.15*sin(t*1.9)); CO1.rotation_euler=(0,-.12+.05*sin(t*1.5),0)
        pb=pose(t,[(E[8],REP),(T["b13"]-.2,REP),(T["b13"],SEN),(m-.1,SEN),(m+.3,FEL)]); br,co=pb
        if t>ad: b1,c1=mano(t); br=(br[0],b1); co=(co[0],c1)
        bouncy(.62,0,.12,rz=.72,p=CO2,sin_piernas=True,boca=bc(.4),ojos=oj,cej=.8,br=br,co=co,cab=(nod-.08,.08*sin(t*1.8),0),mira=(.12,-.08),sq=resp,ris=.5+.3*(t>ab)); CR.parent=CO2
        js=abs(sin(t*2*pi*1.4))*(t>ab); copito(-.98,0,.16+.12*js,rz=.75,boca=cc(.4),ojos=oc,cab=(-.1,0,0),orej=(-.3*js,-.3*js),br=((-.4,1.2+1.0*js,0),(-.4,-1.2-1.0*js,0)),ris=.5); FUE.scale=(.45+.08*sin(t*47),)*3; FL_.energy=90
        p0=Vector((cx+2.0,-.4,1.5)); p1=Vector((FX-.05,2.9,.05)); g_=vu; p=p0.lerp(p1,g_)+Vector((0,-1.2*sin(g_*pi),1.6*sin(g_*pi))); ju=ss(t,T["s3"]-.5,T["s3"]-.1); p=p+Vector((-1.45*ju,-1.9*ju,.85*ju)); lucero(p[0],p[1],p[2]+.08*sin(t*4),ry=6.283*vu+.12*sin(t*3),boca=max(ec(.45),.0),ojos=oe,s=.85+.25*vu,ris=.6*(t>ab),luz=34+30*vu,rz=-.1-.35*ju)
        if 0<vu<1: estela(t,lambda q:(p0.lerp(p1,ss(q,m-.1,ab))+Vector((0,-1.2*sin(ss(q,m-.1,ab)*pi),1.6*sin(ss(q,m-.1,ab)*pi)))))
        elif t>=ab: chispas(t,ab,(FX,2.4,.6),26,3.2,1.0,1.4)
        for i,(e,b_,oj_,bf,l) in enumerate(FAM):
            al=ss(t,m-.3,m+.2); bai=.16*abs(sin(t*2*pi*.8+i*.9))*al; e.location=(l[0],l[1],l[2]+bai+.08*sin(t*1.7+i)); b_.rotation_euler=(0,.16*sin(t*2*pi*.8+i*1.3)*(.4+.6*al),(-.35 if t<m else -.12)*(1 if i else .6)); bf(.25+.4*al+.12*sin(t*6+i)*al); cierra(oj_,ojo(t,i*.43),.6*ss(t,ab,ab+.3)); h=.25*reb(t-ab,2.2) if i==0 else 0; b_.scale=(1+.2*h,1,1-.2*h)
        z1=ss(t,m-.2,ab); z2=ss(t,ad-.1,ad+.6); mx=FX-3.4+2.3*z1-2.5*z2; cama((mx,-12.0+1.2*z1-1.2*z2,1.5),(mx,2,1.5),40)
    else:                                                    # 9. buenas noches
        fondo(0); u=t-E[9]; mi=ss(t,T["b15"]-.45,T["b15"]-.05); sa=ss(t,T["b15"]+.2,T["b15"]+.5); br,co=pose(t,[(E[9],REP),(T["b15"],REP)]); b1,c1=mano(t,f=1.6); b1=(b1[0],-b1[1],0); c1=(c1[0],-c1[1],0); br=(mezc((br[0],),(b1,),sa)[0],br[1]); co=(mezc((co[0],),(c1,),sa)[0],co[1]); du=ss(t,E["fin"]-.2,E["fin"]+.6)
        bouncy(-.75,0,0,rz=.28*(1-mi)+.10*mi,boca=bc(.18),ojos=oj*(1-du),cej=.5,ris=.5*(1-du),br=br,co=co,mira=(.14*(1-mi),-.30*(1-mi)),cab=(-.36*(1-mi)+nod+.05*mi,.10*sin(t*1.1)*mi,.0),sq=resp*1.4); cola(t,.22,.5)
        copito(.45,.05,0,rz=-.30,boca=.10,ojos=(oc if u<2 else 1-ss(u,2,3.2)),cab=(-.32*(1-ss(u,2,3.4))+.12*ss(u,2,3.4),-.30*ss(u,2,3.4),0),orej=(.25+.05*sin(t*2),.25+.05*sin(t*2)),sq=.03*sin(t*2*pi*.4),ry=-.10*ss(u,2,3.4),ris=.3)
        gu=1-.98*max(0,1-abs(u-1.9)/.3); L1.location=(-17,58,23); lucero(3.7,9,4.75+.10*sin(t*1.6),ry=.12*sin(t*1.4),rz=-.1,boca=.45,ojos=1,s=1.9+.12*reb(u-1.9),ris=.45,luz=60); a_,b_=SOJ[1][1],SOJ[1][2]; a_.rotation_euler=(-(.98*gu-.12),0,0)
        if u>1.6: chispas(t,E[9]+1.9,(3.7,8.6,4.75),18,2.4,.6,1.3)
        cama((.9-.5*mi,-9.4+1.0*mi,1.75),(1.2-.5*mi,0,2.2-.25*mi),37+2*mi)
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
            elif (k//24)%m!=n or os.path.exists(f"g/{k:05d}.png"): continue
            t0=time.time(); cuadro(k/24); sc.render.filepath=f"{D_}/g/tmp{n}.png"; bpy.ops.render.render(write_still=True); os.replace(f"g/tmp{n}.png",f"g/{k:05d}.png"); print(k,round(time.time()-t0,1),flush=True)
