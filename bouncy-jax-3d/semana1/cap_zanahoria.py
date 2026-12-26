ZX=.35; LU=(((-.12,.28,0),(-1.35,-.15,0)),((-.6,0,0),(-.9,.25,0)))
def migas(t,t0,l):                                            # migajas que saltan al morder
    for i,m in enumerate(MIG[:10]): u=lo((t-t0)/.5); a=i*2.4; m.location=(l[0]+.55*cos(a)*u,l[1]-.35*u-.05*i%3,max(.05,l[2]*(1-u*u)+.5*u*(1-u))) if t>t0 else (0,0,-90)
def cachete(s): 
    CB.scale=CB.scale; CN.scale=(1+.22*s,1+.12*s,1-.04*s)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.35; e=E; CN.scale=(1,1,1)
    if t<e[2]:                                               # llega Bouncy; Copito muerde a escondidas
        x=kf(t,[(e["entra"],-8.0),(3.2,X)]); an=ss(t,e["entra"],e["entra"]+.2)*(1-ss(t,2.8,3.2)); vu=en(t,e["mira"]+.1,e["traga"]-.2,.35); m1,m2=e["muerde"],e["ma"]; mor=en(t,e["mira"]+.6,e["traga"]-.7,.2)
        bou(t,x,rz=.34+.65*an-.78*vu,anda=an,sor=.7*en(t,T["b0"]-.2,T["b0"]+.7),p=pose(t,[(3.2,FEL),(e["mira"],FEL),(e["mira"]+.4,SEN),(e["traga"]-.2,SEN),(e["traga"]+.2,FEL)]),mira=(.10-.25*vu,.12-.3*vu),dcab=(-.14*vu,0,-.25*vu))
        xc=1.75-.55*mor; ch=.5+.5*sin(t*2*pi*3.2); cop(t,xc,.1,0,rz=-.48-.45*mor+.35*en(t,e["mira"],e["mira"]+.55),hop=1-ss(t,e["mira"]-.3,e["mira"]),boca=max(.95*hc,.12,.8*en(t,m1-.2,m1,.08),.8*en(t,m2-.2,m2,.08),(.15+.25*ch)*en(t,m2+.1,e["traga"])),dcab=(.10*mor*sin(t*9),0,.20*sin(t*8)*en(t,e["mira"],e["mira"]+.6)),br=((-1.2,-.2,0),(-1.2,.2,0)) if mor>.5 else ((-.35,.4,0),(-.35,-.4,0)),dorej=(-.2*mor,)*2); cachete(en(t,m1,e["traga"]+9))
        (ZA if t<m1 else ZB).location=(ZX,0,0); q=ZA if t<m1 else ZB; f=.06*reb(t-m1,4,5)+.06*reb(t-m2,4,5); q.rotation_euler=(0,f,0); q.scale=(1.05,)*3; migas(t,m1,(ZX+.5,-.3,1.3)); a=1-ss(t,.1,1.4); z=en(t,e["mira"]+.4,e["traga"]+.1,.5); cama((.15+.65*z,-9.2+1.3*z,1.95),(.15+.65*z,0,1.75+2.6*a),40)
    elif t<e[3]:                                             # ¡falta un pedazo!
        w=T["b1"]; yn=en(t,T["c1"]-.1,T["c1"]+d["c1"]+.2); sa=.45*max(0,1-abs((t-w-.15)/.22)); bou(t,X,0,sa,rz=.42,sor=1-ss(t,T["b2"]-.1,T["b2"]+.2),p=pose(t,[(e[2],FEL),(w,ARR),(T["b2"]-.1,ARR),(T["b2"]+.2,APR)]),mira=(.16,.14),dorej=.4*reb(t-w-.4)); ZB.location=(ZX,0,0); ZB.scale=(1.05,)*3; migas(9,0,(ZX+.5,-.3,1.3)); cachete(1-.6*ss(t,T["c1"]-.4,T["c1"]-.1))
        ch=.5+.5*sin(t*2*pi*3.2); cop(t,1.75,rz=-.35,dcab=(.05,0,.42*sin(t*9)*yn),boca=max(.95*hc,.10+.15*ch*(t<T["c1"]-.5)),mov=0) if 0 else cop(t,1.75,rz=-.35,dcab=(.05,0,.42*sin(t*9)*yn),boca=max(.95*hc,.10+.15*ch*(t<T["c1"]-.5)),br=((-.35-.4*yn,.4+.5*yn,0),(-.35-.4*yn,-.4-.5*yn,0))); z=ss(t,T["c1"]-.4,T["c1"]); cama((.15+.5*z,-8.6+1.0*z,1.95),(.15+.5*z,0,1.75-.05*z),40)
    elif t<e[4]:                                             # detective
        g=ss(t,e[3]+.05,e[3]+.35); GOR.scale=(g*(1+.25*reb(t-e[3]-.3,3,4))+.01,)*3; bou(t,X+.2,rz=.30,p=pose(t,[(e[3],REP),(e[3]+.4,LU)]),dcab=(-.05,.10,0),dsq=.10*reb(t-e[3]-.3)); LUP.location=girado((X+.2,0,.03*sin(t*3)),.30,(.42,-.80,1.32)); LUP.rotation_euler=(0,.25*sin(t*2.2),.2); LUP.scale=(1.15*g+.01,)*3
        ZB.location=(ZX+.15,.5,0); ZB.scale=(1.05,)*3; cop(t,1.85,rz=-.40,dcab=(0,.10*sin(t*2),.12*sin(t*2.6)),cab=(-.12,.05,.30*sin(t*2.4)),dorej=(.15,.0)); cachete(.4*(1-ss(t,T["c2"]-.2,T["c2"]))); z=ss(t,e[3],e[3]+1.2)*(1-ss(t,T["c2"]-.3,T["c2"]+.2)); cama((.15-.7*z,-8.8+2.0*z,1.95),(.15-.7*z,0,1.75+.25*z),40)
    elif t<e[5]:                                             # sigue las migajas hasta el arbusto
        s0,s1,s2=e["sigue"],e["llega"],e["salta"]; x=kf(t,[(s0,-2.7),(s1,.35)]); an=.6*en(t,s0,s1-.2); ag=1-ss(t,s1,s1+.3); GOR.scale=(1,)*3
        bou(t,x,0,0,rz=.42+.25*an,anda=an,cuerpo=(.30*ag,0,0),p=LU,dcab=(.10*ag,0,0),mira=(.10,.30*ag),sor=.6*en(t,s2,s2+.8)); LUP.location=girado((x,0,0),.42+.25*an,(.36,-.95-.25*ag,1.30-.45*ag)); LUP.rotation_euler=(.4*ag,.15*sin(t*4),.2); LUP.scale=(1.15,)*3
        for i,m in enumerate(MIG): xx=-1.9+i*.27; m.location=(xx,-.75-.10*sin(i*2),.05) if xx>x+.15 else (0,0,-90)
        ARU.location=(2.25,-.35,0); ARU.scale=(1.0,)*3; ARU.rotation_euler=(0,.05*sin(t*26)*en(t,s1-.2,s2-.1),0)
        ju=ss(t,s2,s2+.18); cop(t,2.25,.25-.0*ju,-.55+.75*ju+.35*max(0,reb(t-s2-.1,1.6,3)),rz=-.55,sor=ju,dcab=(0,.16*sin(t*2.2)*(1-ju),0),br=((-.3,.4+1.9*ju,0),(-.3,-.4-1.9*ju,0)),orej=(.10*sin(t*7)*(1-ju)-.2*ju,)*2)
        if t>s2:
            for i,q in enumerate(HOJ): u=t-s2; a=i*2.1; q.location=(2.25+1.3*cos(a)*u,-.6,1.0+2.2*u-2.4*u*u+.3*sin(a)*u) if u<1.1 else (0,0,-90); q.rotation_euler=(u*6+i,u*5,0)
        cama((.3,-8.8,1.9),(.3,0,1.55+.1*ju),40)
    else:                                                    # perdon y a compartir
        p3=en(t,T["c3"]-.1,e["hip"]+.3); h=t-e["hip"]; hp=.35*max(0,1-abs((h-.18)/.18)); co_=e["come"]; un=ss(t,e["ultimo"],e["ultimo"]+.2); ch=.5+.5*sin(t*2*pi*3); mo=en(t,co_,e["ultimo"],.2); ri=ss(t,e["ultimo"]+.5,e["ultimo"]+.8)
        GOR.scale=(1-ss(t,co_-.3,co_)+.01,)*3; bou(t,X+.05,rz=.40+.10*mo,p=pose(t,[(e[5],PEN),(T["c3"],PEN),(T["b8"],FEL),(co_-.2,FEL),(co_+.1,CAR),(e["ultimo"],CAR),(e["ultimo"]+.4,FEL)]),boca=max(.95*hb,.2)*(1-mo)+(.1+.5*ch)*mo+.6*ri*(.7+.3*ch),dcab=(.10*mo*ch,0,0),ojos=oj if mo<.5 and ri<.5 else .35,ris=.5*mo+.4*ri)
        cop(t,1.75,.1,hp,rz=-.42-.15*mo,tri=.65*p3*(h<0),sor=.6*(0<h<.5),boca=max(.95*hc,.12,.6*(0<h<.35))*(1-mo)+(.1+.55*(1-ch))*mo+.6*ri*ch,hop=en(t,T["c4"],T["c4"]+.7),dcab=(.12*mo*(1-ch)+.10*p3,0,0),br=((-.9*p3-.35,.4-.5*p3,0),(-.9*p3-.35,-.4+.5*p3,0)))
        k=lo((t-co_)/(e["ultimo"]-co_)); n=int(k*5)/5; s=1.05*(1-n); ZB.location=(ZX+.12,0,0) if s>.05 and t<e["ultimo"] else (0,0,-80); ZB.scale=(1.05*(1-.25*n),1.05*(1-.25*n),max(.05,s)); ZB.rotation_euler=(0,.05*sin(t*18)*mo,0)
        for i,m in enumerate(MIG): u=((t-co_)*1.8+i/16)%1; a=i*2.4; m.location=(ZX+.12+.9*cos(a)*u,-.45-.3*u,max(.05,1.3*(1-k)+.6*u-1.6*u*u)) if mo>.5 else (0,0,-90)
        z=en(t,T["c3"]-.3,e["hip"]+.5,.4); cama((.15+.6*z,-8.8+1.5*z,1.95),(.15+.6*z,0,1.75-.05*z),40)
