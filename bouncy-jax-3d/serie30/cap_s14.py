BUN=BUM.node_tree.nodes["Principled BSDF"]
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; dentro(e[2]<=t,0 if t<e[2] else .10+.90*ss(t,e["bur"]+.2,e["bur"]+1.6)); BUN.inputs["Emission Strength"].default_value=.05 if t<e[2] else .9; BUN.inputs["Emission Color"].default_value=lin("FFE9A8"); BUN.inputs["Alpha"].default_value=.32 if t<e[2] else .55
    if t<e[2]:
        AX=2.45; ARP.location=(AX,2.0,0); puerta(1+.03*sin(t*2)); LZP.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=1.8; an=1-ss(t,1.3,1.6); X=-1.75; v=e["va"]; k=ss(t,v,v+1.2); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); x=kf(t,[(.1,-8.0),(1.6,X)])+2.6*k; aw=en(t,v+.05,v+1.2)
        bou(t,x,.0-.2*sin(pi*k),rz=.45*(1-pg*.9)+.45*an+.45*aw,anda=max(an,aw),p=pose(t,[(1.6,FEL),(T["b1"]-.1,SEN),(T["b1"]+.7,SEN),(v,FEL)]),mira=(.14*(1-pg),.10)); chis(t,-.25+2.0*k,-.4,rz=.35+.5*aw-.6*pg,hop=.5+.3*aw); cop(t,(-3.35 if t<T["c0"]-.4 else -3.35)+0+2.6*k+.35*ss(t,T["c0"]-.3,T["c0"]+.1),-.35,rz=.55+.3*aw,anda=aw,hop=.25*en(t,T["c0"],T["c0"]+d["c0"]),dcab=(0,.2*sin(t*6)*en(t,T["c0"]-.2,T["c0"]+.8),0)); a=1-ss(t,.1,1.4); cama((.2,-9.4,2.1),(.2,0,1.85+2.7*a),40)
    else:
        X=-1.7; C3=2.3; b_=e["bur"]; w=t-b_; CX=.35; COF.location=(CX,1.2,0); P=e["preg"]; Bq=t>=e[5]
        for i,q in enumerate(BUR):                                    # burbujas que alumbran
            rq=random.Random(i*5+1); p1,p2,p3,p4=[rq.uniform(-1,1) for _ in range(4)]; u=w-.05*i
            if u>0: k=1-math.exp(-1.3*u); q.location=(.9+(3.0*p1-.9)*k,-.7+(1.6+1.2*p3)*k,1.45+(1.55+1.0*p2)*k+.10*sin(t*1.3+i)); q.scale=((.17+.07*p4)*min(1,u*4)+.001,)*3
        if t<e[3]:
            fu=math.exp(-4*w) if w>=0 else 0; in_=ss(t,b_-.5,b_-.05)*(w<0); s=en(t,b_+.3,T["b4"]+.9); mi_=en(t,e[2],b_); c_=en(t,e["cof"],e[3]+1); TAP.rotation_euler=(0,0,0)
            bou(t,X,rz=.38,p=pose(t,[(e[2],CAR),(T["b3"]-.1,CAR),(T["b3"]+.2,SEN),(b_,SEN),(b_+.4,ARR),(e["cof"],ARR),(T["b5"]+.1,SEN)]),mira=(.12+.10*sin(t*2.4)*mi_,.05),dcab=(-.12*s,.14*sin(t*2.4)*mi_,0),dsq=.012*sin(t*36)*mi_*.8,sor=.5*s); chis(t,1.05,-.35,rz=-.30+.3*c_,boca=max(.95*hab("d",t),.9*fu,.14,.4*s),dcab=(-.25*in_+.25*fu-.15*s,0,0),alas=.35+.7*fu,hop=.5*s); cop(t,C3,rz=-.55,dsq=.02*sin(t*38)*mi_,br=((-1.1,-.4,0),(-1.1,.4,0)) if mi_>.5 else BA(.4+.8*s),sor=.5*s,dorej=(.5*mi_,)*2); cama((.3,-8.0,1.9),(.3,0,1.65),40)
        elif t<e[4]:
            a=e["ab"]; o=ss(t,a,a+.5); te=en(t,a-.3,a); TAP.rotation_euler=(-1.75*o-.12*reb(t-a-.5,3,5)*(t>a+.5)+.03*sin(t*40)*te,0,0); m=ss(t,a+.35,a+1.0); s=en(t,a+.2,e[4]+1); COF.location=(CX,.5,0); MAR.rotation_euler=(0,0,0)
            if m>.01: flota(t,(CX,.15-.5*m,.7+1.75*m),0,.25+.62*m); chispas(t,a+.2,(CX,-.2,1.0),18,2.2,1.2,1.0)
            bou(t,X,-.1,rz=.42,p=pose(t,[(e[3],PEN),(T["c1"],PEN),(a-.3,SEN),(a+.2,SEN),(a+.45,ARR)]),mira=(.14,.18-.25*m),dcab=(.10-.18*m,.05,0),sor=.7*s); chis(t,1.75,-.5,rz=-.75,hop=.6*en(t,T["c1"],a),sor=.5*s,dcab=(-.1*m,0,0)); cop(t,2.75,-.1,rz=-.75,hop=.9*en(t,T["c1"]-.1,T["c1"]+d["c1"]),sor=.6*s); cama((.3,-7.6,1.85),(.3,0,1.62),40)
        elif not Bq:                                                   # el mapa de cerca
            n_=e["no"]; TAP.rotation_euler=(-1.75,0,0); z=ss(t,n_-.1,n_+.3); w8=ss(t,T["b9"]-.1,T["b9"]+.4)*(1-z); flota(t,(.55,-.6,1.75),0,1.35); s=en(t,n_,T["b12"]+.8); mm=en(t,T["d1"]-.1,T["b9"]); bou(t,-1.95,-.25,rz=.55,p=pose(t,[(e[4],SEN),(T["b10"],SEN),(T["b10"]+.3,ARR),(n_,ARR),(n_+.2,ARR),(T["b12"]+.3,SEN)]),mira=(.16,.10),dcab=(.02,.10,0),sor=.8*s); chis(t,1.55,-1.15,rz=.55-.0*mm,hop=.9*mm,s=.72,dcab=(-.20,.0,0),br=BA(.4+1.5*mm)); cop(t,2.55,-.55,rz=-.55,sor=.6*s,hop=.6*en(t,T["c2"],T["c2"]+d["c2"]),br=BA(.4+1.1*en(t,T["c3"],T["c3"]+1)))
            for i,q in enumerate(FIJ[:8]): v=(t*.5+i/8)%1; q.location=(.0+.7*sin(i*2.4),-1.0,2.0+1.0*v) if not z else (0,0,-90); q.scale=(1.0*en(t,T["b8"],T["b10"]+1)*(1-v)*v*4+.001,)*3
            cama((.25,-7.1+.3*z,1.85),(.25,0,1.72),40)
        else:
            TAP.rotation_euler=(-1.75,0,0); flota(t,(CX+.15,.1,2.15),-.05,.95); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); bou(t,X,-.2,mira=mi,p=pose(t,[(e[5],SEN),(P+.5,PEN)]),**pg); chis(t,1.35,-.65,rz=-.40+.3*ss(t,P,P+.4),dcab=(0,.1*sin(t*2),0)); cop(t,2.45,-.3,rz=-.5+.35*ss(t,P,P+.4)); z=ss(t,P+.2,e["fin"]+2); cama((.3,-7.8+.7*z,1.85),(.3,0,1.64),40)
