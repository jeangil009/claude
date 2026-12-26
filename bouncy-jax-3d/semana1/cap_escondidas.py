TAP=(((-1.9,.10,0),(-1.9,-.10,0)),((-1.0,-.35,0),(-1.0,.35,0))); COT=((-2.0,-.25,0),(-2.0,.25,0))
def encima(t,x,y,z,rz,dc=(0,0,0),**k):                        # Copito sentado en la cabeza de Bouncy
    l=girado((x,y,z),rz,(0,-.02+.9*dc[0]*-1,2.30)); cop(t,l[0],l[1],l[2],rz=rz+k.pop("drz",0),pi_=(-1.25,-1.25),**k); CR.scale=(.86,)*3
def hojas(t,t0,x,z=.9):
    for i,q in enumerate(HOJ): u=t-t0; a=i*2.1; q.location=(x+1.4*cos(a)*u,-.8,z+2.4*u-2.6*u*u+.3*sin(a)*u) if 0<u<1.1 else (0,0,-90); q.rotation_euler=(u*6+i,u*5,0)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.2; e=E; CR.scale=(1,1,1); AX,TX_=-2.7,3.3
    if t<e[4] or t>=e[4]: ARU.location=(AX,-.25,0); ARL.location=(TX_,1.0,0)
    if t<e[2]:                                               # Copito cuenta, Bouncy corre
        x=kf(t,[(.1,-7.5),(1.7,X),(e["corre"],X),(e["corre"]+1.5,-6.5)]); an=1-ss(t,1.3,1.7)+ss(t,e["corre"],e["corre"]+.15); iz=ss(t,e["corre"],e["corre"]+.2); bou(t,x,-1.2*0+.9*iz,rz=.34+.6*(an*(1-iz))-1.15*iz,anda=lo(an),hop=.8*en(t,T["b0"],T["b0"]+1.2),p=FEL); q=ss(t,e["tapa"],e["tapa"]+.25)
        cop(t,1.5,hop=.8*en(t,T["b0"]+.3,T["b0"]+1.5)*(1-q),br=((-.35-1.65*q,.4-.65*q,0),(-.35-1.65*q,-.4+.65*q,0)),ojos=1-.95*q if q>.3 else oc,dcab=(.12*q,.07*sin(t*7)*q,0)); a=1-ss(t,.1,1.4); cama((.1,-9.6,1.95),(.1,0,1.75+2.6*a),40)
    elif t<e[3]:                                             # los cuernos lo delatan
        s=ss(t,e["sale"],e["sale"]+.22); p=e["pasa"]; xb=AX; te=.02*sin(t*30)*(1-s)*en(t,p+.6,e["sale"]); ARU.rotation_euler=(0,.05*sin(t*22)*en(t,e[2],e[2]+.7)+te,0)
        bou(t,xb,.45,-1.33+1.33*s+.55*max(0,sin(pi*lo((t-e["sale"])/.55))),rz=.25,p=pose(t,[(e["sale"],REP),(e["sale"]+.2,ARR),(T["b2"]+.5,ARR),(T["b2"]+.9,APR)]),sor=.8*en(t,e["sale"],T["b2"]+.4),mira=(.10+.12*sin(t*2.3)*(1-s),.10),dcab=(0,.0,.16*sin(t*2.3)*(1-s)),dorej=.9*(1-s)); hojas(t,e["sale"],AX)
        xc=kf(t,[(T["c1"]+.2,1.6),(p+.9,-.4),(p+1.3,-.4),(T["c2"]-.3,-1.35)]); v=abs(kf(t+.05,[(T["c1"]+.2,1.6),(p+.9,-.4),(p+1.3,-.4),(T["c2"]-.3,-1.35)])-xc)*20; an=lo(v)
        ap=en(t,T["c2"]-.1,T["c3"]+.8); q=1-ss(t,T["c1"]-.2,T["c1"]); cop(t,xc,-.55,rz=-.48-.45*an-.15*ap,anda=an,cab=(-.12+.1*q,0,.55*sin(t*3.2)*en(t,p+.75,p+1.6)),br=((-.35-1.65*q,.4-.65*q,0),(-.35-1.65*q-1.0*ap*(1-q),-.4+.65*q+.35*ap,0)),hop=en(t,T["c3"],T["c3"]+.8),ojos=.05 if q>.5 else oc); z=ss(t,T["c1"]+.5,p+1.4); cama((-.4-.75*z,-8.8+.6*z,1.95),(-.4-.75*z,0,1.62),40)
    elif t<e[4]:                                             # Copito se sube a su cabeza
        q=ss(t,e["tapb"],e["tapb"]+.3)*(1-ss(t,T["b4"]-.35,T["b4"]-.05)); u=lo((t-e["trepa"])/.55); w=t-e["trepa"]-.55; bou(t,X,rz=.30,p=tuple(mezc(a,b,q) for a,b in zip(FEL if t<T["b4"]-.4 else APR,TAP)),ojos=.04 if q>.4 else oj,dsq=.16*reb(w,3,4),dcab=(.05*q,0,.40*sin(t*2.4)*ss(t,T["b4"],T["b4"]+.3)),mira=(.10+.2*sin(t*2.4)*(t>T["b4"]),.08))
        if u<1: l=girado((X,0,0),.30,(0,-.02,2.30)); cop(t,1.5+(l[0]-1.5)*u,.1+(l[1]-.1)*u,l[2]*u+1.6*sin(pi*u),hop=en(t,T["c4"],T["c4"]+.7),anda=0,br=((-.3,.4+1.8*(u>0),0),(-.3,-.4-1.8*(u>0),0))); CR.scale=(1-.14*u,)*3
        else: encima(t,X,0,-.10*reb(w,3,4),.30,rie=.9*en(t,e["trepa"]+.8,T["b4"]),drz=.40*sin(t*2.4)*ss(t,T["b4"],T["b4"]+.3),br=((-.9,.1,0),(-.9,-.1,0)))
        z=ss(t,e["trepa"]-.2,e["trepa"]+.6); cama((.1-.5*z,-9.2-.9*z,1.95+.4*z),(.1-.5*z,0,1.75+.45*z),40)
    elif t<e[5]:                                             # lo busca por todas partes
        P=[(e[4],X),(e[4]+.6,-1.5),(e["arbol"],-1.5),(e["arbol"]+1.1,2.0)]; x=kf(t,P); an=lo(abs(kf(t+.05,P)-kf(t-.05,P))*6); d1=en(t,e[4]+.4,T["b6"]-.05); d2=en(t,e["arbol"]+.9,T["b8"]-.05); no=en(t,T["b6"],T["b6"]+.5)+en(t,T["b8"],T["b8"]+.6); r=.30-1.0*d1+.55*d2+.5*an*(t>e["arbol"]); dc=(.22*(d1+d2),0,.35*sin(t*11)*no)
        bou(t,x,-.1,rz=r,anda=an,cuerpo=(.22*(d1+d2),0,0),p=pose(t,[(e[4],PEN),(e["arbol"],PEN),(T["b7"],PEN),(T["b8"],APR)]),dcab=dc,mira=(.1,.2*(d1+d2))); encima(t,x+.10*(d1*-1+d2)*2,-.1-.45*(d1+d2),-.16*(d1+d2)+.05*abs(sin(t*9.4))*an,r,rie=ss(t,T["c5"]-.05,T["c5"]+.15),drz=.35*sin(t*11)*no-.0,sor=.4*an,br=((-1.2,-.1,0),(-1.2,.1,0)) if t>T["c5"]-.1 else ((-.4,.5,0),(-.4,-.5,0)),ry=.12*sin(t*9.4)*an)
        ARU.rotation_euler=(0,.05*sin(t*24)*en(t,T["b5"]+.3,T["b6"]),0); cx=kf(t,[(e["arbol"],-1.1),(e["arbol"]+1.1,1.2)]); cama((cx,-9.8,2.3),(cx,0,2.15),40)
    else:                                                    # sorpresa
        a=T["c6"]; k=ss(t,a-.2,a+.05)*(1-ss(t,T["b9"]+.3,T["b9"]+.7)); ri=ss(t,e["risa"],e["risa"]+.3); so=en(t,a+.1,T["b9"]+.6); f=.15*reb(t-a-.1,3,3); bou(t,X+.6,rz=.18,rie=ri,sor=so,p=pose(t,[(e[5],PEN),(a,PEN),(a+.2,ARR),(T["b9"]+.7,ARR),(e["risa"],FEL)]),mira=(0,.12-.5*k),dsq=f,dorej=.4*reb(t-a-.1))
        encima(t,X+.6,-.30*k,.10*k+.15*max(0,reb(t-a,2,3)),.18,rie=ri,rx=.75*k,sor=0,boca=max(.95*hc,.4),br=((-.3,2.2*so+.4,0),(-.3,-2.2*so-.4,0)),hop=0); z=ss(t,e[5],a); cama((-.3,-9.6+.8*z,2.3),(-.3,0,2.15+.05*z),40)
