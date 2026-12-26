XH=.35
def burb(t,t0,l,n=14):
    w=t-t0
    for i,q in enumerate(BUR[:n]):
        rq=random.Random(i*7+3); a,b1,b2,b3=[rq.uniform(-1,1) for _ in range(4)]; u=w-.05*i
        if 0<u<3.6: k=min(1,u*4); r=(.17+.07*b3)*k*(1 if u<3.4 else max(0,(3.6-u)/.2)); q.location=(l[0]+(.35+2.1*b1)*(1-math.exp(-1.6*u))+.10*sin(u*3+i),l[1]-.5*(1-math.exp(-2*u))+.15*b2,l[2]+(.75*a+.25)*(1-math.exp(-2*u))+.38*u+.05*sin(u*4+i)); q.scale=(r+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.35; C3=2.2; NIDO.location=(XH,0,.02)
    if t<e[2]:
        em=en(t,T["b1"]-.1,e[2]+1); huevo(XH,0,.06,ry=.07*sin(t*30)*em*abs(sin(t*3)),brillo=.2+.2*em,tin=.1,grieta=.96); patita(t,XH-.02,-.585,1.05,1,1); x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,hop=.6*em*(1-hb),p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,ARR)]),mira=(.16*(1-pg),.2*(1-pg))); cop(t,C3,rz=-.5,hop=.8*em); a=1-ss(t,.1,1.4); cama((.3,-8.6,1.9),(.3,0,1.65+2.6*a),40)
    elif t<e[3]:                                             # nace
        p=e["pum"]; w=t-p; te=ss(t,e["cr"],p)*(w<0); ab=ss(w,0,.12); fl=lo(w/1.0); 
        if w<0: huevo(XH,0,.06+.10*te*abs(sin(t*20)),ry=.13*sin(t*40)*te,sq=.05*sin(t*33)*te,brillo=.3+.65*te,color="FFE27A",tin=.1,grieta=1); patita(t,XH-.02,-.585,1.05,1-ss(t,e["cr"],e["cr"]+.2),0)
        else:
            huevo(XH,0,.06,sq=.06*reb(w,3,3),brillo=.5*(1-ss(w,.3,1.5)),abre=1,vuela=0); HA.location=(7.5*fl,-.2,.35+5.2*fl-2.6*fl*fl) if w<1 else (0,0,-90); HA.rotation_euler=(0,6.0*fl,0); HA.scale=(1,1,1)
            su=ss(w,.15,.65); chis(t,XH,-.02,-.45+.88*su+.10*reb(w-.6,2.5,3),rz=-.05,hop=0,sor=.6*en(t,p+.5,T["b3"]+.8),ojos=(1 if w>1.0 else ss(w,.7,1.0)) if ojo(t,.6)>.6 else ojo(t,.6),br=((-.35,2.0*su+.35*sin(t*6)*su,0),(-.35,-2.0*su+.35*sin(t*6)*su,0)),alas=.2+.8*su,dcab=(0,.12*sin(t*2.4),.25*sin(t*1.7))); chispas(t,p,(XH,-1.0,1.3),26,3.4,1.6,1.3)
        s=en(t,p,T["b4"]+d["b4"]); bou(t,X-.12*s,rz=.42,sor=.9*s,p=pose(t,[(e[2],APR),(p,APR),(p+.15,ARR),(T["b4"]+1.0,ARR),(T["c1"],APR)]),mira=(.16,.14)); cop(t,C3+.1*s,rz=-.5,sor=.9*en(t,p,T["c1"]-.1),hop=.7*en(t,T["c1"],T["c1"]+d["c1"])); cl=en(t,p+.6,T["b3"]+.2,.6); cama((.3,-8.2+1.5*cl,1.9),(.3,0,1.68),40,.05*math.exp(-5*w) if w>0 else 0,t)
    elif t<e[4]:                                             # estornudo de burbujas
        huevo(XH,.0,.06,abre=1); HA.location=(0,0,-90); a,b_=e["ach"],e["bur"]; w=t-b_; in_=ss(t,a,b_-.1)*(w<0); fu=max(0,math.exp(-5*w)) if w>=0 else 0; rj=en(t,b_+.9,e[4]+1); chis(t,XH,-.02,.43+.10*fu,rz=-.25,boca=max(.95*hab("d",t)*(w<0),.35*in_,.9*fu,.14,.5*rj),ojos=(1-.9*in_)*(1-.95*(fu>.3))*(ojo(t,.6)) if rj<.5 else .12,dcab=(-.35*in_+.40*fu,0,.0),alas=.3+.8*fu+.3*in_,rie=.8*rj if w>1 else 0,dsq=-.05*in_+.10*fu,dorej=(-.3*in_+.5*fu,)*2); burb(t,b_,(XH-.15,-.55,1.62))
        co=en(t,e["cos"],a,.15); s=en(t,b_,T["b7"]+.4); bou(t,X-.12*s,rz=.42,sor=.8*s,p=pose(t,[(e[3],SEN),(T["b5"]+.1,SEN),(T["b6"],PEN),(b_,PEN),(b_+.15,ARR),(T["b7"]+.8,ARR),(T["b7"]+1.1,FEL)]),mira=(.16,.16),rie=.7*en(t,T["d1"],e[4]+1)); cop(t,C3,rz=-.5,sor=.7*s,hop=.8*en(t,T["c2"],T["c2"]+d["c2"]),rie=.7*en(t,T["d1"],e[4]+1),dcab=(-.15*en(t,b_+.3,T["d1"]),.2*sin(t*2)*en(t,b_+.3,T["d1"]),0)); cama((.3,-7.6,1.9),(.3,0,1.68),40)
    else:                                                    # ¿mama?
        NIDO.location=(3.1,1.4,.02); huevo(3.1,1.4,.06,abre=1); HA.location=(0,0,-90); a=e["abz"]; k=ss(t,a,a+.6); B5=t>=e[5]; xd=.55-.88*k; hj=en(t,T["b8"]+.6,T["d2"]+d["d2"]) if not B5 else 0; af=en(t,a+.5,DUR+9); mm=en(t,T["d3"]-.1,T["d3"]+d["d3"]+.3) if not B5 else 0
        chis(t,xd,-.25*k,0,rz=-.35-.45*k+(.75*ss(t,e["preg"],e["preg"]+.4) if B5 else 0),hop=.9*hj,rie=0,br=((-1.35*k-.3,.25,0),(-1.35*k-.3,-.25,0)),dcab=(-.25*k*(1-(ss(t,e["preg"],e["preg"]+.4) if B5 else 0)),0,.10*sin(t*2)*k),ris=.35*af*(not B5),alas=.35+.2*k*sin(t*5),pi_=(.6*sin(t*16)*en(t,a,a+.6),-.6*sin(t*16)*en(t,a,a+.6)))
        if mm>.05:
            for i,q in enumerate(FIJ[:8]): v=((t-T["d3"])*.6+i/8)%1; q.location=(-.4+.8*sin(i*2.4),-1.0,1.3+1.6*v); q.scale=(1.2*mm*(1-v)*v*4+.001,)*3
        s=en(t,T["b9"]-.3,T["b9"]+d["b9"]) if not B5 else 0; pg=pregunta(t,e["preg"],rz=.36); no=en(t,T["b10"],T["b10"]+d["b10"]) if not B5 else 0; mb=(1-s)*k*(not B5); mi=pg.pop("mira"); pg["dcab"]=(.20*k*(not B5)*(1-s),pg["dcab"][1],.32*sin(t*9)*no)
        bou(t,X,rz=pg.pop("rz"),sor=.95*s,p=pose(t,[(e[4],SEN),(T["d2"]+.5,FEL),(a+.4,FEL),(a+.7,CARI),(T["b9"]-.3,CARI),(T["b9"],ARR),(T["b9"]+.7,ARR),(T["b10"]-.1,APR),(e[5],APR),(e[5]+.3,PEN),(e["preg"],PEN),(e["preg"]+.4,CARI)]),mira=(mi[0]+.06,mi[1]+.20*mb),**pg)
        cop(t,2.15,rz=-.5+.35*(ss(t,e["preg"],e["preg"]+.4) if B5 else 0),rie=.8*en(t,T["b9"]+.2,T["c3"]-.05)*(not B5),hop=.5*en(t,T["b8"],T["d2"]+.5)); z=ss(t,e["preg"]+.2,e["fin"]+2) if B5 else 0; cama((.3-.2*z,-7.9+.9*z,1.88),(.3-.2*z,0,1.64),40)
CARI=(((-.35,.9,0),(-.95,-.05,0)),((-.4,1.1,0),(-.5,.2,0)))
