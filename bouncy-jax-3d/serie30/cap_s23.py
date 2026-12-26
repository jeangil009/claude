def sueno(t,ps):                                               # ps: [(t,0/1)]; 1 dormido
    k=0
    for a,v in ps: k=k+(v-k)*ss(t,a,a+(.7 if v else .25))
    return k
def roncar(t,k,x,y,z):
    for i,e in enumerate(ZZZ): u=(t*.42+i/3)%1; e.location=(x+.35*u+.15*sin(u*7),y,z+1.3*u) if k>.8 else (0,0,-90); e.scale=((.30+.35*u)*min(1,(1-u)*5)*k,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.95; C3=2.65; OX,OY=.55,1.0; z_=sueno(t,[(e["z1"],1),(e["w2"],0),(e["z2"],1),(e["w3"],0),(e["z3"],1)]); sob=(reb(t-e["w2"],2.5,3)*(t>e["w2"])+1.3*reb(t-e["w3"],2.5,3)*(t>e["w3"]))
    l=ss(t,e["luz"],e["luz"]+.6); cueva(.12+.58*l,.25+.6*l); bo_=en(t,e["z1"]-.1,e["z1"]+.5)+en(t,e["z2"]-.1,e["z2"]+.5)+.9*en(t,e["z3"]-.05,e["z3"]+.45); cs=en(t,e["cos"]+.2,e[3]) ; hO=hab("o",t); ha=en(t,T["o0"]-.1,T["o0"]+d["o0"])
    if t<e["luz"]+.2: OJS.location=(OX,OY-.8,2.42); OJS.scale=(1.1,1.1,1.1*max(0,1-2.5*l)*max(.05,ojo(t,.4))+.001)
    P=e["preg"]; Bq=t>=P
    oso(t,OX,OY,0,rz=-.12+.03*sin(t*1.1),boca=max(.95*hO,.85*bo_,.14*z_*(1+sin(t*1.6))),ab=1-z_,cab=(.30*z_-.10*bo_-.15*sob+.04*sin(t*1.6)*z_,.05*sin(t*1.3),.16*z_),br=((-.35-1.9*bo_*.6-1.5*ha,.30+.5*ha,0),(-.35-1.1*bo_,-.30,0)),sq=.05*sob+.03*sin(t*1.6)*z_,ris=.4*cs*0); roncar(t,z_,OX+.75,OY-.6,2.9)
    pj=lambda **k:None
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); s=en(t,e["luz"]+.2,T["b1"]+d["b1"]); u=(1-pg)*(1-an); bou(t,x,-.35,rz=.55*(1-pg*.92)+.35*an,anda=an,sor=.8*s,dcab=(-.12*u,.08*u,0),mira=(.14*(1-pg),.12-.16*u),p=pose(t,[(1.6,FEL),(e["luz"]+.2,FEL),(e["luz"]+.5,ARR),(T["b2"]-.1,ARR),(T["b2"]+.2,SEN),(T["b3"]-.1,SEN),(T["b3"]+.2,CAR)])); cop(t,C3,-.35,rz=-.75,sor=.7*s,dcab=(-.25,0,0),br=BA(.4+1.2*s)); chis(t,1.55,-1.0,rz=-.5-.3*u,sor=.6*s,dcab=(-.2*u,-.3*u,0)); a=1-ss(t,.1,1.4); cama((.35,-9.0,2.1),(.35,0,1.80+1.8*a),40)
    elif t<e[3]:
        cx=ss(t,T["d0"]-.1,e["cos"]); bou(t,X,-.35,rz=.58,p=pose(t,[(e[2],CAR),(T["b4"]-.1,CAR),(T["b4"]+.15,FEL),(T["b5"]-.1,FEL),(T["b5"]+.2,PEN),(T["b6"]-.1,PEN),(T["b6"]+.2,CAR)]),mira=(.14,-.02),dcab=(-.12,.08,0),rie=.7*cs); cop(t,C3,-.35,rz=-.75,dcab=(-.22,0,0),rie=.7*cs); chis(t,1.55-.25*cx,-1.0+.90*cx,.55*cx,rz=-.6-1.6*cx*0-.4*cx,alas=.35+(.9+.7*sin(t*30))*cx,br=((-1.5+.6*sin(t*20)*cs,.1,0),(-1.5-.6*sin(t*20)*cs,-.1,0)) if cx>.5 else BA(.6),rie=.6*cs,dcab=(-.12,-.25,0)); cama((.35,-8.6,2.05),(.35,0,1.80),40)
    elif t<e[4]:
        g=max([math.exp(-7*(t-a))*(t>=a) for a in GOLP]+[0]); mu=en(t,e["bum"]-.1,e["w3"]); TAM.location=(2.15,-1.15,0); TAM.scale=(1.05,1.05,1.05*(1-.10*g)); ri=en(t,T["o2"],e[4]+1)
        bou(t,X,-.35,rz=.50,p=pose(t,[(e[3],PEN),(T["b7"]+.1,SEN),(e["bum"]-.1,SEN),(e["bum"]+.1,ARR),(e["w3"]+.2,ARR),(e["w3"]+.5,FEL)]),dcab=(-.08,.10*sin(t*2*pi*2)*mu,0),hop=.7*mu,mira=(.14,.0)); cop(t,2.85,-.75,rz=-.55,br=((-1.35+.55*sin(t*2*pi*4)*mu-.3*g,-.25,0),(-1.35-.55*sin(t*2*pi*4)*mu-.3*g,.25,0)),hop=.4*mu,sor=.4*en(t,e["w3"],e["w3"]+.8),dcab=(-.12,0,0)); chis(t,-.55,-1.0,rz=.3,hop=.8*mu,br=BA(1.6+.6*sin(t*16)*mu) if mu>.3 else BA(.5),boca=max(.95*hab("d",t),.7*mu),dcab=(-.15*(1-mu),.2,0))
        if mu>.2:
            for i in range(6): v=(t*.9+i/6)%1; q=NOTA[i]; q.location=(2.1+.9*sin(i*2.4),-1.4,1.0+1.7*v); q.scale=(.8*(1-v)*min(1,v*6)+.001,)*3
        for i in range(4):                                  # estrellas para mostrar la prueba
            q=EST[i] if i<3 else None
            if q: k=ss(t,T["o2"]+.5+.25*i,T["o2"]+.8+.25*i)*(1-ss(t,e[4]-.3,e[4])); q.location=(1.55+.6*i,.2,3.05+.28*sin(i*1.4)+.05*sin(t*2+i)); q.scale=(.20*k+.001,)*3
        cama((.35,-8.9,2.1),(.35,0,1.84),40)
    else:
        q_=ss(t,P,P+.4); s=en(t,e["z3"]+.3,T["b11"]+.6); cu=en(t,T["o3"],e["z3"]); pg=pregunta(t,P,rz=.52); mi=pg.pop("mira"); pg["dcab"]=(-.12*(1-q_)+.10*cu,pg["dcab"][1]+.08*(1-q_),0); bou(t,X+.15*cu,-.35,mira=(mi[0],mi[1]-.12*(1-q_)),sor=.5*s,p=pose(t,[(e[4],SEN),(T["o3"],SEN),(T["o3"]+.3,CAR),(e["z3"]+.2,CAR),(e["z3"]+.5,ARR),(P,ARR),(P+.4,PEN)]),**pg); cop(t,C3-.15*cu,-.45,rz=-.70+.4*q_,dorej=(-.2*cu,)*2,dcab=(-.18*(1-q_),0,0),br=BA(.4+1.3*s)); chis(t,1.55,-1.05,rz=-.7+.5*q_,dcab=(-.18*(1-q_),-.2*(1-q_),0),sor=.5*s); z=ss(t,P+.2,e["fin"]+2); cama((.35,-8.9+.7*z,2.1),(.35,0,1.82),40)
