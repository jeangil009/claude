MX_,MY_=.35,-.25
def arc(t,a,p,q,l=.55,h=1.0): u=lo((t-a)/l); return tuple(x+(y-x)*u for x,y in zip(p,q))[:2]+(p[2]+(q[2]-p[2])*u+4*h*u*(1-u),),u
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.75; C3=2.35; TOP=(MX_,MY_,1.15)
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.0),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); a0=T["b2"]-.1; z=3.5*(1-ss(t,a0,a0+.35)); mochila(MX_,MY_,z if t>a0-.05 else -80,0,-.0+.14*reb(t-a0-.35,3,5)*(t>a0+.35)); bou(t,x,-.1,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,ARR),(a0,ARR),(a0+.4,SEN)]),mira=(.14*(1-pg),.12)); chis(t,1.35,-.5,rz=-.45,hop=.6*en(t,T["b1"],T["b1"]+1.4)); cop(t,C3+.2,-.05,rz=-.5,hop=.6*en(t,T["b1"],T["b1"]+1.4)); a=1-ss(t,.1,1.4); cama((.35,-8.6,1.95),(.35,0,1.70+2.6*a),40)
    elif t<e[3]:                                             # Copito quiere llevar todo
        ap,po=e["ap"],e["pop"]; w=t-po; fl=(w>0); w=max(0,w); full=ss(t,e["i1"]+.5,e["i3"]+1.4); squ=en(t,ap,po-.03,.15); 
        def cosa(o,a,s0,rot,vx,vz,k=1.0):
            p,u=arc(t,a,(C3-.3,-.4,1.1),(MX_+rot[2],MY_-.05,1.25+rot[3]))
            if t<a: return
            if fl: p=(p[0]+vx*w,p[1]-.35*w,max(rot[4],p[2]+vz*w-4.6*w*w)); 
            o.location=(p[0],p[1],p[2]-.18*squ*(not fl)); o.rotation_euler=(rot[0],rot[1]+(5*w*(1 if vx>0 else -1) if fl and p[2]>rot[4]+.01 else 0),0); o.scale=(s0*k,)*3
        cosa(ALM,e["i1"],.80,(0,.25,-.12,.30,.35),-.9,4.6); cosa(PEL,e["i2"],.85,(0,0,.30,.42,.40),1.3,5.2)
        for i in range(10): cosa(MZA[i],e["i3"]+.12*i,1.0,(0,.5*sin(i*2.4),-.42+.09*i,.05+.18*(i%3),.03),(-2.4+.52*i),4.0+.25*((i*3)%4))
        mochila(MX_,MY_,0,1-.35*squ,-.10*full*(not fl)-.05*sin(t*30)*squ+.18*reb(w,3,4)*fl); s=en(t,po,po+1.0); ct=en(t,e["i1"]-.2,e["i3"]+1.2)
        bou(t,X+.35*en(t,ap-.2,po,.2),-.1,rz=.42+.2*en(t,ap-.2,po,.2),p=pose(t,[(e[2],SEN),(e["i2"],SEN),(e["i3"]+.2,APR),(T["b3"]-.1,APR),(T["b3"]+.1,CAR),(ap-.1,CAR),(ap+.1,APL),(po-.02,APL),(po+.12,ARR),(T["b4"]-.05,ARR),(T["b4"]+.3,CAR)]),mira=(.15,.14),sor=.8*s,dcab=(.10,.05,0)); chis(t,-.55,.75,rz=.1,sor=.6*s,hop=.4*ct); cop(t,C3,-.05,rz=-.55,br=((-1.6-.6*sin(t*9),.1,0),(-1.6+.6*sin(t*9),-.1,0)) if ct>.4 else BA(.4+1.1*s),sor=.6*s,hop=.45*ct); cama((.35,-8.6,2.0),(.35,0,1.72),40)
    elif t<e[4]:                                             # solo lo importante
        ci=e["ci"]; cie=ss(t,ci,ci+.25); mochila(MX_,MY_,0,1-cie,.12*reb(t-ci-.25,3,5)*(t>ci+.25)-.0); 
        def mete(o,a,s0,y0=1.9):
            v=ss(t,a,a+.25); u=ss(t,a+.95,a+1.35); o.location=(MX_+.0,MY_-.15,(y0+.05*sin(t*4))*(1-u)+.55*u); o.scale=(s0*v*(1-.75*u)*(u<.98)+.001,)*3
        a=e["a1"]; v=ss(t,a,a+.25); f=ss(t,T["b7"]+.1,T["b7"]+.7); ALM.location=(MX_-.0+3.8*f,MY_-.2,2.0+1.0*f); ALM.rotation_euler=(0,2.5*f,0); ALM.scale=(.95*v*(f<.98)+.001,)*3; mete(AGB,e["a2"],1.0,1.65); mete(ROL,e["a3"],1.15,2.0); ROL.rotation_euler=(0,1.25,0); mete(FRS[0],e["a4"],.95,1.65); mete(MZA[0],e["a5"],1.5,1.55)
        no=en(t,T["b7"]-.05,T["b7"]+.5); si=en(t,T["b9"]-.05,T["b9"]+.5)+en(t,T["b11"]-.05,T["b11"]+.6); bou(t,X,-.1,rz=.36,p=pose(t,[(e[3],SEN),(a,SEN),(T["b7"],CAR),(T["b7"]+.5,CAR),(e["a2"]+.2,SEN),(ci,SEN),(T["b12"],ARR)]),mira=(.15,.06),dcab=(.16*abs(sin(t*8))*si,0+.30*sin(t*13)*no,0)); chis(t,1.45,-.55,rz=-.5,hop=.8*en(t,T["d0"]-.1,T["d0"]+d["d0"])+.6*en(t,T["b12"],e[4]+1),dcab=(-.08,.25*sin(t*13)*no,0)); tr=en(t,T["c3"]-.2,T["c3"]+d["c3"]+.2); cop(t,C3+.3,-.05,rz=-.55,feliz=1-.9*en(t,T["b7"],T["b7"]+.8)-.4*tr,dorej=(.5*tr,)*2,hop=.6*en(t,T["b12"],e[4]+1)); 
        if 0<t-ci-.2<1: chispas(t,ci+.2,(MX_,-.8,1.4),16,2.0,1.4,.9)
        cama((.35,-8.0,1.9),(.35,0,1.68),40)
    else:                                                    # la mochila se mueve sola
        P=e["preg"]; m1=en(t,e["mu"],e["mu"]+.7,.08); m2=en(t,e["mu2"],e["mu2"]+.6,.08); m3=.5*en(t,P+.6,DUR+9)*(sin(t*3.2)>.2); m=max(m1,m2,m3); s=en(t,e["mu"]+.15,T["b15"]); mochila(MX_,MY_,.10*abs(sin(t*13))*m,.16*m*abs(sin(t*9)),.06*sin(t*26)*m,ry=.12*sin(t*17)*m); pg=pregunta(t,P,rz=.38); mi=pg.pop("mira"); q_=ss(t,P,P+.4); pg["dcab"]=(.10*s*(1-q_),pg["dcab"][1],0); bou(t,X-.12*s,-.1,sor=.8*s,mira=(mi[0]+.05,mi[1]+.12*(1-q_)),p=pose(t,[(e[4],ARR),(T["d1"],FEL),(e["mu"],FEL),(e["mu"]+.25,ARR),(T["b14"]+.8,ARR),(T["b15"]-.1,SEN),(P,SEN),(P+.4,PEN)]),**pg); chis(t,1.45+.15*s,-.5,rz=-.5+.35*q_,hop=.8*en(t,T["d1"]-.1,T["d1"]+d["d1"]),sor=.7*s); cop(t,C3+.3,rz=-.5+.35*q_,sor=.7*s,br=BA(1.5,-.5) if T["c4"]-.1<t<T["c4"]+d["c4"]+.2 else BA(.4+.8*s),dcab=(0,.25*sin(t*8)*en(t,T["c4"],T["c4"]+d["c4"]),0)); z=ss(t,P+.2,e["fin"]+2); cama((.35,-8.3+.9*z,1.9),(.35,0,1.66),40)
APL=(((-1.25,-.1,0),(-1.25,.1,0)),((-.15,0,0),(-.15,0,0)))
