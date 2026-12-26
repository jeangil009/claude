LU=(((-.12,.28,0),(-1.05,-.10,0)),((-.6,0,0),(-1.0,.25,0))); e1_=S1.energy
def lupa(x,rz,t,s=1.15): LUP.location=girado((x,0,.03*sin(t*3)),rz,(.42,-.80,1.32)); LUP.rotation_euler=(0,.25*sin(t*2.2),.2); LUP.scale=(s+.01,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; GOR.scale=(1,1,1)
    if t<e[2]:
        g=ss(t,e["gor"],e["gor"]+.3); GOR.scale=(g*(1+.25*reb(t-e["gor"]-.25,3,4))+.01,)*3; X=-1.25; x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); pg=1-ss(t,T["b1"]+d["b1"],T["b1"]+d["b1"]+.3); huevo(.45,.9,0,ry=.04*sin(t*2)); bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(e["gor"],FEL),(e["gor"]+.4,LU)]),dsq=.10*reb(t-e["gor"]-.25),mira=(.05,.05)); 
        if g>.02: lupa(x,rz=.42*(1-pg*.9),t=t,s=1.15*g)
        cop(t,2.1,rz=-.45,sor=.6*en(t,e["gor"]+.1,T["b1"]+.6),hop=.6*en(t,T["b1"]+.3,e[2]+1)); a=1-ss(t,.1,1.4); cama((.3,-8.6,1.95),(.3,0,1.68+2.6*a),40)
    elif t<e[3]:                                             # miden la huella: caben los dos
        de=ss(t,e["den"],e["den"]+.6); HUEL[0].location=(.5,-.35,.03); HUEL[0].scale=(1.35,1.35,1); me=en(t,T["b2"]-.1,e["den"]); jb=.55*sin(pi*de); jc=.7*sin(pi*ss(t,e["den"]+.15,e["den"]+.65)); dc=ss(t,e["den"]+.15,e["den"]+.65); ag=en(t,e[2],T["c0"]+.5)
        bou(t,-1.75+1.75*de,-.05-.35*de,jb,rz=.42-.12*de,p=pose(t,[(e[2],LU),(e["den"],LU),(e["den"]+.2,ARR),(T["b3"]+d["b3"],ARR),(T["b4"],PEN),(T["b5"]-.1,PEN),(T["b5"]+.2,CAR if False else APR)]),dcab=(.25*ag*(1-de),.0,.30*sin(t*8)*en(t,T["b5"],T["b5"]+.7)),mira=(.12,.12+.2*ag*(1-de)),sor=.5*en(t,T["b3"],T["b3"]+.7)); 
        if de<.05: lupa(-1.75,.42,t)
        cop(t,2.55-1.15*dc,-.45,jc,rz=-.50,hop=.7*en(t,T["b3"]+.1,T["b3"]+d["b3"]),sor=.6*en(t,T["c0"]-.1,T["c0"]+.4),dcab=(0,.2*en(t,T["c1"]-.1,T["c1"]+d["c1"]),0),br=((-.3,1.9*en(t,T["c0"]-.1,e["den"])+.4,0),(-.3,-1.9*en(t,T["c0"]-.1,e["den"])-.4,0))); cama((.4,-8.8,2.9),(.4,0,1.55),40)
    elif t<e[4]:                                             # siguen el rastro
        P=(-3.6,.2,4.0); 
        for i,q in enumerate(HUEL[:3]): q.location=(P[i],-.75,.03); q.scale=(.95,.95,1)
        xb=kf(t,[(e[3],-5.0),(e["h1"],-2.0),(e["h2"]-.3,-2.0),(e["h2"]+.7,1.9),(e["h3"]-.75,1.9),(e["h3"]+.1,5.2)]); v=(kf(t+.05,[(e[3],-5.0),(e["h1"],-2.0),(e["h2"]-.3,-2.0),(e["h2"]+.7,1.9),(e["h3"]-.75,1.9),(e["h3"]+.1,5.2)])-xb)/.05; an=min(1,abs(v)/2); fi=ss(t,e["h3"]+.1,e["h3"]+.4); up=ss(t,T["b9"]-.1,T["b9"]+.2); ag=(1-fi)*.9
        bou(t,xb,.1,rz=.50+.35*an-.25*fi,anda=an,cuerpo=(.22*ag,0,0),p=pose(t,[(e[3],LU),(e["h3"]+.1,LU),(T["b8"]+.1,APR),(T["b9"]-.1,APR),(T["b9"]+.2,SEN)]),dcab=(.12*ag-.25*up,.0,0),mira=(.12,.25*ag-.35*up)); 
        if fi<.05: LUP.location=girado((xb,.1,0),.50+.35*an,(.36,-1.15,.95)); LUP.scale=(1.15,)*3; LUP.rotation_euler=(.4,.15*sin(t*4),.2)
        cop(t,xb-1.75,-.15,rz=.55+.4*an-.1*fi,anda=an,dcab=(.15*ag-.25*up,.30*sin(t*3)*en(t,T["c2"]-.1,T["c2"]+d["c2"]),0),br=((-.3,1.2,0),(-.3,-1.2,0)) if t>T["c2"]-.1 else ((-.35,.4,0),(-.35,-.4,0))); cx=xb-.6; cx=max(-2.2,min(4.7,cx)); cama((cx,-9.2,2.7),(cx,0,1.50),40)
    else:                                                    # la sombra gigante
        w=t-e["som"]; xs=8.6-3.9*w; sombra(xs,-.2,1.25,sin(w*4)); dentro=max(0,1-abs(xs-0)/4.6); S1.energy=2.3*(1-.55*min(1,dentro*1.5)); huevo(.55,.7,0,ry=.05*sin(t*22)*min(1,dentro*2)*0+.08*sin(t*7)*en(t,e["som"]+.6,T["c3"]+1),brillo=.55*en(t,e["som"]+.9,T["b11"],.5),color="FFD25A"); s=en(t,e["som"]+.6,T["c3"]+d["c3"]); X=-1.35; lk=lo(-xs/4,-1,1); pg=pregunta(t,e["preg"],rz=.34); up=en(t,e["som"]+.5,T["b11"]+.2); pg["dcab"]=(-.28*up,pg["dcab"][1]-.0,0); mi=pg.pop("mira"); pg["rz"]=pg["rz"]-.5*lk*up*0-.35*(lk+1)/2*up
        bou(t,X,sor=.9*s,mira=(mi[0]-.15*lk*up,mi[1]-.35*up),p=pose(t,[(e[4],FEL),(e["som"]+.6,FEL),(e["som"]+.9,ARR),(T["c3"]+.6,ARR),(T["b11"]-.1,SEN),(e["preg"],SEN),(e["preg"]+.4,APR)]),**pg); cop(t,2.2,rz=-.5+.35*ss(t,e["preg"],e["preg"]+.4),sor=.9*s,dcab=(-.25*up,0,0),dorej=(.35*s,)*2,br=((-1.5*s-.35,.7,0),(-1.5*s-.35,-.7,0))); z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.4,-9.0+1.0*z,2.4-.3*z),(.4,0,1.55),40)
_c=cuadro
def cuadro(t): GOR.scale=(1,1,1); _c(t)
