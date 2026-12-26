def asco(t,a,b): return en(t,a,b,.12)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.5; C3=2.3; D3=.45; BC=(D3-.10,-.80,.92)
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-7.5),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); r=en(t,T["b0"]+.7,T["b0"]+1.6,.1); bou(t,x,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.3,ARR)]),mira=(.14*(1-pg),.14)); chis(t,D3,-.25,rz=-.3,br=((-1.0,-.35,0),(-1.0,.35,0)),dsq=.06*sin(t*38)*r,dcab=(.2*(1-en(t,T["b1"],e[2]+1)),0,0),hop=.6*en(t,T["b1"]+.5,e[2]+1)); cop(t,C3,rz=-.5); a=1-ss(t,.1,1.4); cama((.35,-8.6,1.9),(.35,0,1.66+2.6*a),40)
    elif t<e[3]:                                             # pasto y zanahoria
        c1,c2,cc=e["co1"],e["co2"],e["cc"]; h=(-.62,-.72,1.18); g1=ss(t,e[2]+.05,e[2]+.35); 
        if t<c1+.42: u=ss(t,c1-.1,c1+.3); PST.location=tuple(a+(b-a)*u for a,b in zip(h,BC)); PST.rotation_euler=(.1,-.5*u,0); PST.scale=(1.25*g1+.001,)*3
        elif t<T["d0"]+1.3:
            w=t-T["d0"]
            for i,q in enumerate(HOJ[:10]): a=i*2.4; v=1.0+.8*((i*3)%5)/5; ok=w>0; q.location=(BC[0]-.15+cos(a)*v*w*.8-.5*w,BC[1]-.2-w*.5,1.0+1.6*w*(.6+.4*sin(a))-3.4*w*w) if ok else (0,0,-90); q.rotation_euler=(w*6+i,w*4,i); q.scale=(.8,)*3
        if t>e["zz"]:
            a=ss(t,e["zz"],e["zz"]+.4); u=ss(t,c2-.1,c2+.25)-ss(t,T["d1"],T["d1"]+.4); k=ss(t,T["c1"]-.1,T["c1"]+.4); zp=tuple(p_+(q_-p_)*u for p_,q_ in zip((-.55,-.80,.55),(BC[0]+.05,BC[1]-.15,.62))); zp=tuple(p_+(q_-p_)*k for p_,q_ in zip(zp,(C3-.42,-.75,.02))); m=lo((t-cc)/1.1); Z_=ZA if t<cc+.1 else ZB; Z_.location=zp; Z_.rotation_euler=(.35*k,-.25+.55*u,0); Z_.scale=((.52*a*(1-.35*m)*(t<cc+1.15)+.001),)*3
            if t>cc:
                for i,q in enumerate(MIG[:10]): v=((t-cc)*1.8+i/10)%1; q.location=(C3-.2+.35*sin(i*2.4),-.75-.2*v,1.0+.25*v-1.1*v*v) if t<cc+1.2 else (0,0,-90)
        ma=en(t,c1+.4,T["d0"]-.05)+en(t,c2+.35,T["d1"]-.05); f_=asco(t,T["d0"]-.05,T["b3"]+.8)+asco(t,T["d1"]-.05,T["b5"]+.5); no=en(t,T["d1"],T["d1"]+d["d1"]+.2)
        bou(t,X,rz=.40,p=pose(t,[(e[2],SEN),(c1+.2,SEN),(T["b3"]-.1,CAR),(T["b3"]+.7,CAR),(e["zz"],SEN),(c2+.2,SEN),(T["b5"]-.1,CAR),(e[3]-.5,CAR)]),mira=(.14,.16),dcab=(.06,.05,0)); chis(t,D3,-.25,rz=-.40+.25*lo(f_),boca=max(.95*hab("d",t),.14+.25*abs(sin(t*11))*ma,.55*f_),feliz=1-1.9*lo(f_),ojos=.30 if f_>.4 else ojo(t,.6),dcab=(-.12*f_,.45*sin(t*13)*no,.10*sin(t*20)*f_*(1-no)),orej=(.5*f_,)*2,br=((-.7,1.3*f_+.3,0),(-.7,-1.3*f_-.3,0))); cm=en(t,cc,cc+1.1); cop(t,C3,rz=-.5+.3*ss(t,T["c1"],T["c1"]+.3),hop=.6*en(t,T["c0"],T["c0"]+d["c0"]),br=((-1.25,-.3,0),(-1.25,.3,0)) if t>T["c1"] else BA(.4),**({"boca":.15+.5*abs(sin(t*14)),"ris":.4} if cm>.3 else {})); cama((.35,-8.0,1.8),(.35,0,1.58),40)
    elif t<e[4]:                                             # la fresa
        ro,c3,am=e["ro"],e["co3"],e["am"]; w=t-ro; a_=.5*pi
        if w>-.0:
            v=ss(t,ro,ro+.8); u=ss(t,c3-.1,c3+.3); fx=5.2+(1.25-5.2)*v; p0=(fx,-.9,.03); FRS[0].location=tuple(p_+(q_-p_)*u for p_,q_ in zip(p0,(BC[0]+.08,BC[1]-.18,.72))) if t<am+.25 else (0,0,-80); FRS[0].rotation_euler=(0,-9*(1-v)-.25*(1-u),0); FRS[0].scale=(1.05*(1-.75*ss(t,c3+.35,am+.2)),)*3
        mt=ss(t,T["d3"]-.1,T["d3"]+.5)
        for i in(1,2,3):
            q=FRS[i]; cm=T["d3"]+.7+.32*(i-1); u=ss(t,cm-.25,cm); p0=((1.15,-1.0,.03+.0*i),(1.55,-.8,.03),(.95,-1.25,.03))[i-1]; z=1.8*(1-ss(mt,.1*i,.5+.15*i)) if mt>0 else 0
            if mt>0: q.location=(p0[0]+(BC[0]+.1-p0[0])*u,p0[1]+(BC[1]-.15-p0[1])*u,p0[2]+z+(.75-p0[2])*u); q.scale=(.95*(1-.99*ss(t,cm,cm+.12)),)*3
        ma=en(t,c3+.35,am+.35)+en(t,T["d3"]+.8,e[4]-.3); f=en(t,am+.2,e[4]+1); q_=en(t,e[3],ro+.3)
        for i,g in enumerate(FIJ[:10]): v=(t*.6+i/10)%1; g.location=(D3+.9*sin(i*2.4),-.9,1.0+1.5*v); g.scale=(1.2*f*(1-v)*v*4+.001,)*3
        bou(t,X,rz=.40,p=pose(t,[(e[3],PEN),(ro+.3,PEN),(T["b7"]-.1,SEN),(c3+.4,SEN),(T["b8"]-.1,FEL),(T["b8"]+.1,ARR),(T["b9"]-.2,ARR),(T["b9"]+.1,SEN),(e[4]-.2,FEL)]),mira=(.14,.18),dcab=(-.12*q_,.08,0)); chis(t,D3,-.25,rz=-.40+.75*en(t,ro+.4,c3)*1.0,hop=.8*en(t,T["d2"]-.1,T["d2"]+1.2)+.5*en(t,T["d3"]-.1,T["d3"]+.6),boca=max(.95*hab("d",t),.14+.4*abs(sin(t*12))*ma),br=((-.9,.2,0),(-.9,-.2,0)) if ma>.3 else BA(.4+1.4*en(t,am+.3,T["b8"]+.6)),orej=(.25*sin(t*9)*f,)*2,col=.6*sin(t*9)*f,ris=.3*f); cop(t,C3,rz=-.5,hop=.7*en(t,T["c2"],T["c2"]+d["c2"]),br=((-1.3,.1,0),(-.35,-.4,0)) if ro<t<c3 else BA(.4),dcab=(.15*en(t,ro,c3),0,0)); cama((.35,-7.8,1.8),(.35,0,1.56),40)
    else:                                                    # empieza a crecer
        P=e["preg"]; S=1+.35*ss(t,e["g1"],e["g1"]+.25)+.45*ss(t,e["g2"],e["g2"]+.25)+.70*ss(t,e["g3"],e["g3"]+.3)+.25*ss(t,e["fin"]-.2,e["fin"]+.1); g=sum(.13*reb(t-e[q]-.2,3.2,4) for q in("g1","g2","g3")); s=en(t,e["g1"]+.1,T["c3"]+d["c3"]); dx=.55*(S-1); pg=pregunta(t,P,rz=.36,x=0); mi=pg.pop("mira"); up=ss(t,e["g2"],e["g3"]+.3)*(1-ss(t,P,P+.4)); pg["dcab"]=(-.16*up,pg["dcab"][1],0)
        bou(t,X-.45*(S-1),-.1,sor=.9*s,mira=(mi[0]+.05,mi[1]-.18*up),p=pose(t,[(e[4],FEL),(e["g1"],FEL),(e["g1"]+.25,ARR),(T["c3"]+.6,ARR),(P,PEN)]),**pg); chis(t,D3+.25*dx,.05+.45*(S-1),s=S*(1+.02*sin(t*40)*en(t,e["g1"]-.3,e["g1"],.1)),rz=-.12,dsq=g,ojos=1 if s>.3 else ojo(t,.6),sor=.5*s,dcab=(.22*up,.18*sin(t*2.2),0),br=BA(.5+.9*s,-.3)); 
        for q in("g1","g2","g3"): 
            if 0<t-e[q]<1: chispas(t,e[q],(D3+.25*dx,-1.2,1.0+.3*S),16,2.4,1.4,.8)
        cop(t,C3+.55*(S-1),-.1,rz=-.55+.35*ss(t,P,P+.4),sor=.9*s,dcab=(-.25*up,0,0)); k=S-1; z=ss(t,P+.2,e["fin"]+2); cama((.35+.10*k,-8.0-1.25*k+.6*z,1.85+.28*k),(.35+.10*k,0,1.6+.28*k),40)
