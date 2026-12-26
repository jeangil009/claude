SOP=(((-.55,.65,0),(-.55,-.65,0)),((-.7,-.6,0),(-.7,.6,0)))
CHS=[ell((0,0,-90),(.10,.08,.10),CHI,None,seg=12) for _ in range(22)]
def pop(t,t0,l,v=2.4,dur=.9):
    rr=random.Random(int(t0*10)); u=t-t0
    for q in CHS:
        a,b=rr.uniform(0,2*pi),rr.uniform(.4,1)
        if 0<=u<dur: q.location=(l[0]+cos(a)*b*v*u,l[1]-.4*b,l[2]+sin(a)*b*v*u+.6*v*u-2.6*u*u); q.scale=(max(.01,(.5+v/3)*(1-u/dur)*(.6+b*.6)),)*3
def bola(l,r,t,t0): s=r*(1+.05*sin(t*9)+.10*reb(t-t0,3,3)); GOM.location=l; GOM.scale=(s,s,s*(1-.04*sin(t*7)))
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.2; e=E
    for q in CHS: q.location=(0,0,-90)
    if t<e[2]:
        x=kf(t,[(.2,-7.5),(1.8,X)]); an=1-ss(t,1.4,1.8); bou(t,x,rz=.34+.65*an,anda=an,hop=0,p=pose(t,[(1.8,FEL),(T["b1"],FEL),(T["b1"]+.3,APR)]),dsq=.10*reb(t-1.8)); cop(t,hop=en(t,1.4,2.4),dcab=(0,.18*ss(t,T["b1"],T["b1"]+.4),0)); cama((.15,-9.2,1.95),(.15,0,1.75+2.6*(1-ss(t,.1,1.6))),40)
    elif t<e[3]:                                             # chiquita y grande
        s1=en(t,e["s1"]-.1,e["p1"],.12); s2=en(t,e["s2"]-.1,e["p2"],.12); so=max(s1,s2); q=en(t,e["p1"]+.05,e["p1"]+.8)+en(t,e["p2"]+.05,e["p2"]+.6)
        bou(t,X,rz=.50,p=mezc(FEL,SOP,so) if 0 else tuple(mezc(a,b,so) for a,b in zip(FEL,SOP)),boca=max(.95*hb,.2)*(1-so)+.12*so,ancho=1-.5*so,ojos=(1-.45*so)*oj if so>.1 else 1,cej=.4+.6*so+.6*q,dcab=(-.10*so+.02*so*sin(t*22),0,0),dsq=-.05*so+.12*reb(t-e["p1"],3,4)+.18*reb(t-e["p2"],3,4),dorej=.35*reb(t-e["p2"],4,3))
        for i in INF: i.scale=(max(.01,.6*so),)*3
        g=lambda r:girado((X,0,0),.50,(.30*r,-.66-.85*r,1.98+.12*r))
        r=.26*ss(t,e["s1"],e["p1"]-.15); 
        if t<e["p1"]: bola(g(r),max(.01,r),t,e["p1"]-.2)
        r=kf(t,[(e["s2"],0),(e["s2"]+.6,.34),(e["s2"]+.8,.32),(e["p2"]-.2,.78)])
        if e["s2"]<t<e["p2"]: bola(g(r),max(.01,r),t,e["p2"]-.3)
        pop(t,e["p1"],g(.26),1.3,.6); pop(t,e["p2"],g(.78),2.6,.9)
        cop(t,sor=.9*so*(r>.3)+.8*q*(t<e["p1"]+2),hop=en(t,T["c0"]-.2,T["c0"]+.6)+en(t,T["c1"],T["c1"]+.9),dsq=.14*reb(t-e["p2"]-.05,3,4),dcab=(-.12*so,0,0)); z=ss(t,e[2],e[2]+.9); cama((.15-.35*z,-9.0+1.2*z,1.95),(.15-.35*z,0,1.78+.12*z),40,.05*math.exp(-7*(t-e["p2"])) if t>e["p2"] else 0,t)
    elif t<e[4]:                                             # gigante: sube, Copito se cuelga y revienta
        so=en(t,e["s3"]-.1,e["p3"]-.1,.15); r=kf(t,[(e["s3"],.02),(e["s3"]+.6,.42),(e["s3"]+.8,.38),(e["s3"]+1.35,.85),(e["s3"]+1.55,.80),(e["sube"],1.22),(e["p3"]-.5,1.35),(e["p3"],1.6)]); u=ss(t,e["sube"],e["agarra"]); tir=ss(t,e["agarra"],e["agarra"]+.35); z=2.1*u-.55*tir+.95*ss(t,e["agarra"]+.5,e["p3"])+.06*sin(t*3); w=t-e["p3"]; k=lo(w/.75)
        if t<e["sube"]: z=0
        x=X+1.0*ss(t,e["sube"],e["p3"]); zt=z
        if w>0: zt=2.5*(1-k*k)
        sw=.16*sin(t*2.6)*u*(w<0); up=ss(t,e["sube"]-.5,e["sube"]+.5)
        bou(t,x,0,zt,rz=.50-.15*u,ry=sw,p=pose(t,[(e[3],FEL),(e["s3"],SOP),(e["sube"],SOP),(e["sube"]+.4,((( -.3,1.5+.3*sin(t*9),0),(-.3,-1.5+.3*sin(t*9),0)),((0,.2,0),(0,-.2,0)))),(e["p3"],ARR)]),boca=(max(.95*hb,.2) if t<e["s3"] else (max(.10,.8*hb) if w<0 else .75)),ancho=1-.45*so*(hb<.2),ojos=oj*(1-.4*so*(1-up)) if t<e["sube"] else 1,cej=.4+1.2*up,dcab=(-.18*up*(w<0),0,0),pie=(.5*sin(t*7)*u,-.5*sin(t*7)*u),mira=(.10,.12-.4*up*(t<T["b7"])+.1),dorej=.5*sin(t*19)*(w>0))
        for i in INF: i.scale=(max(.01,.8*so),)*3
        if w<0 and t>e["s3"]: q=girado((x,0,zt),.50-.15*u,(.30*r*(1-up)+.12+.72*r*up,-.62-.80*r*(1-.80*up),2.02+r*(.12+.80*up))); bola(q,r,t,e["p3"]-.2)
        pop(t,e["p3"],(x+.2,-.8,zt+3.0 if w<0 else 5.0),4.2,1.1)
        # Copito: mira, corre, salta y se cuelga de los patines
        ag=e["agarra"]; xc=kf(t,[(T["b7"],1.5),(ag-.35,x+.05)]); co_=T["b7"]<t<ag-.35
        if t<ag-.35: cop(t,xc,rz=-.48-.7*co_,sor=.8*(t>e["sube"]),anda=1.0*co_,dcab=(-.35*up,0,0),br=((-.4,.4+2.0*up*(not co_),0),(-.4,-.4-2.0*up*(not co_),0)))
        else:
            a=ss(t,ag-.35,ag); zc=max(0,(zt-1.42))*a if w<0 else max(0,(2.5-1.42)*(1-k*k)); cop(t,x+.05+.10*sin(t*2.6)*(w<0)+1.55*k*(w>0),-.05,zc,rz=-.1,br=((-.2,2.7,0),(-.2,-2.7,0)),pi_=(.6*sin(t*12)*a,-.6*sin(t*12)*a),boca=max(.95*hc,.4),ojos=1,dorej=(.3*sin(t*15),)*2,ry=.3*sin(t*2.6)*(w<0))
        ab=ss(t,e["s3"]+.6,e["sube"]+.6); ab2=ss(t,e["sube"],e["sube"]+1.6); cama((.15,-9.0-.6*ab-2.4*ab2,1.95+.6*ab2),(.15,0,1.78+.45*ab+1.15*ab2-1.2*ab2*ss(t,e["p3"]+.1,e["cae"])),40-3*ab2,.10*math.exp(-6*w) if w>0 else 0,t)
    elif t<e[5]:                                             # sentados, llenos de chicle
        w=t-e["cae"]; ri=en(t,e["risa"],e[5]+1); f=.24*reb(w); PEG[0].scale=PEG[1].scale=(1,)*3
        hi=lo(1.2-abs(((t-T["b8"])*.9)%2-1)*1.2) if t>T["b8"]-.1 and ri<.5 else 0
        bou(t,-.95,0,-.70,rz=.32,rie=ri,p=pose(t,[(e["cae"],ARR),(e["cae"]+.4,REP),(T["b8"]-.1,REP),(T["b8"]+.3,CAR),(e["risa"],CAR),(e["risa"]+.4,FEL)]),pie=(-1.32,-1.32),abre=.34,dsq=f,dorej=.4*reb(w),cej=.4+.6*(ri<.5),mira=(.10,.18)); xm=girado((-.95,0,-.70),.32,(.42,-.55,1.25)); 
        L=.9*hi+.05; HIL.location=(xm[0]-.42,xm[1]-.05,xm[2]+.42); HIL.scale=(L,1-.45*hi,1-.45*hi); HIL.rotation_euler=(0,.15*sin(t*3)-.1,-.2)
        if ri>.4 or t<T["b8"]: HIL.location=(0,0,-80)
        cop(t,1.55,rz=-.40,rie=ri,sor=.4*(w<1),dsq=.22*reb(w,3,4),dorej=(.4*reb(w),)*2); z=ss(t,e["cae"]+.5,e["cae"]+1.3); cama((.25,-9.4+2.2*z,1.85),(.25,0,1.50-.10*z),38,.08*math.exp(-6*w),t); chispas(t,e["cae"],(-.3,-.7,.2),16,1.8,2.0,.7)
    else:                                                    # ahora sopla Copito... y se va volando
        s4,v=e["s4"],e["vuela"]; so=ss(t,s4-.1,s4+.1); u=ss(t,v-.6,v+3.4); r=kf(t,[(s4,.02),(s4+.7,.30),(s4+.9,.27),(s4+1.5,.62),(s4+1.7,.58),(v-.2,1.0)]); z=3.0*u*u; sor=ss(t,v,v+.3); ri=ss(t,v+1.5,v+1.8); PEG[0].scale=(.01,)*3
        bou(t,X,rz=.36,p=pose(t,[(e[5],FEL),(T["b9"]+.2,SEN),(T["c4"],APR),(v-.2,APR),(v+.2,ARR),(v+1.5,ARR),(v+1.9,SEN)]),sor=sor*(1-ri),rie=0,dcab=(-.30*u,0,0),mira=(.12,.12-.5*u),hop=0,dsq=.10*reb(t-v,3,4)); 
        if v+1.7<t: b1,c1=mano(t); BRA[1].rotation_euler=b1; ANT[1].rotation_euler=c1
        cop(t,1.5+.5*sin(t*1.3)*u,.1,z,rz=-.30,boca=max(.95*hc,.12)*(1-so)+.05*so+.35*(hc>.1)*so,ojos=1 if so>.5 else oc,feliz=1-.6*sor,br=((-.3-.3*so,.4+(1.2+.4*sin(t*9))*sor,0),(-.3-.3*so,-.4-(1.2+.4*sin(t*9))*sor,0)),pi_=(.6*sin(t*8)*sor,-.6*sin(t*8)*sor),ry=.14*sin(t*2.4)*u,dcab=(-.12*so,0,0))
        if so>.5: xx=1.5+.5*sin(t*1.3)*u; q=girado((xx,.1,z),-.30,(.45*r*sor,-.40-.75*r*(1-.70*sor),.98+r*(.05+1.05*ss(t,v-.6,v)))); bola(q,r,t,v)
        ab=ss(t,v-.4,v+1.4); cama((.15,-9.2-1.6*ab,1.95+.5*ab),(.15,0,1.75+1.25*ab),40-2*ab)
