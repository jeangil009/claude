XH=.35
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.25; e=E
    G_=[(e["r1"]+.30*i) for i in range(2)]+[(e["r2"]+.30*i) for i in range(2)]+[(e["r3"]+.30*i) for i in range(3)]; g=sum(math.exp(-9*(t-q))*(t>=q) for q in G_)
    if t<e[2]:
        huevo(XH,0,0,ry=.03*sin(t*2)); x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); le=en(t,T["b1"]-.1,e[2]+1); bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,SEN),(T["c0"],PEN)]),mira=(.16*(1-pg),.2*(1-pg)),dcab=(.06*le,.18*le,0)); cop(t,2.1-.25*le,rz=-.55,dcab=(.0,.22*en(t,T["c0"]-.2,e[2]+1),0),br=((-.9*en(t,T["c0"]-.1,e[2]+1)-.3,.3,0),(-.35,-.4,0))); a=1-ss(t,.1,1.4); cama((.3,-8.6,1.9),(.3,0,1.62+2.6*a),40)
    elif t<e[3]:                                             # preguntan tocando y el huevo contesta
        tb=lambda k,m:sum(max(0,1-abs(t-(T[k]+.10+i*(d[k]-.1)/m))/.11) for i in range(m)); k1=max(tb("b2",2),tb("b5",3)); k2=tb("c2",2); ab=en(t,e[2]+.05,T["b3"]-.3)+en(t,T["b5"]-.35,e["r3"]-.05); ac=en(t,T["c2"]-.3,e["r2"]-.05); s=en(t,e["r1"]+.05,T["b3"]+d["b3"])+en(t,e["r2"]+.05,e["r2"]+.8)+en(t,e["r3"]+.05,e[3]+1)
        huevo(XH,0,.05*g,ry=.055*g*sin(t*42)+.05*k1-.05*k2,sq=-.04*g,brillo=.12*min(1,g))
        TO_=(((-.3,.8,0),(-1.25-.25*k1,-.25,0)),((-.4,.9,0),(-.35+.5*k1,-.1,0))); bou(t,X+.30*ab,-.15*ab,rz=.42+.12*ab,p=pose(t,[(e[2]-.4,FEL),(e[2]+.2,TO_),(e["r1"],TO_),(e["r1"]+.2,ARR),(T["b3"]+.9,ARR),(T["c1"]+.3,FEL),(T["b4"],SEN),(T["b5"]-.35,SEN),(T["b5"]-.05,TO_),(e["r3"],TO_),(e["r3"]+.25,ARR)]),sor=.8*min(1,s),mira=(.18,.16),dcab=(.08*ab,.14*ab,0)); cop(t,2.05-.45*ac,-.05,rz=-.62,sor=.8*min(1,s),hop=.8*en(t,T["c1"],T["c1"]+d["c1"]),br=((-.4-.95*ac-.3*k2,.15,0),(-.35,-.4,0))); cama((.3,-7.8,1.85),(.3,0,1.62),40,.012*min(1,g),t)
    elif t<e[4]:                                             # la banda
        m,al=e["mus"],e["alto"]; on=en(t,m,al,.1); w=t-m; bt=abs(sin(pi*w/.5)); TAM.location=(1.95,-.75,0); jz=(1-bt)*on; ap=ss(t,T["c3"]-.2,T["c3"]+.1); TAM.scale=(ap*(1+.15*reb(t-T["c3"]-.1)),)*2+(ap*(1-.10*(1-bt)**4*on),); sw=sin(pi*w/.5)*on
        huevo(XH+.10*sw,.05,.38*bt*on,ry=.26*sw,sq=.14*(1-bt)**3*on-.05*bt*on,brillo=.25*on*(.5+.5*bt),color=("FF9AC4","FFE27A","9AD8FF","A8F0C0")[int(w/.5)%4] if w>0 else "FFE27A")
        BA=(((-.2,1.4+1.1*(sw>0),0),(-.2,-1.4-1.1*(sw<=0),0)),((-.1,.5,0),(-.1,-.5,0))); bou(t,X-.05,0,.16*bt*on,rz=.30+.22*sw,p=pose(t,[(e[3],FEL),(T["b6"],ARR),(T["b6"]+.8,ARR),(m-.1,FEL)]) if on<.5 else BA,sor=.5*en(t,T["b6"],T["b6"]+.6),dcab=(0,.16*sw,.12*sw),mira=(.12,.12),rie=0,**({"boca":max(.95*hb,.55)} if on>.5 else {}))
        cop(t,1.98,-.15,.10*bt*on,rz=-.42,br=((-1.15-.75*(sin(2*pi*w/.5)>0)*on,.10,0),(-1.15-.75*(sin(2*pi*w/.5)<=0)*on,-.10,0)) if ap>.3 else ((-.35,.4,0),(-.35,-.4,0)),dcab=(.10*sw,.12*sw,0),dorej=(.25*sw,-.25*sw),**({"boca":max(.95*hc,.5)} if on>.5 else {}))
        for i,q in enumerate(NOTA): u=((w*.42)+i/6)%1; q.location=((-.6,1.2,2.6,-2.3,.4,1.9)[i]+.18*sin(w*3+i),.7,1.9+1.9*u); q.scale=(on*min(1,u*6)*min(1,(1-u)*5)*1.15+.001,)*3; q.rotation_euler=(0,.35*sin(w*4+i*2),0)
        z=ss(t,m-.2,m+.6); cama((.3,-7.8-.9*z,1.85),(.3,0,1.62+.18*z),40)
    else:                                                    # se ilumina
        lu=e["luz"]; k=ss(t,lu,lu+1.1); pu=.80+.20*sin((t-lu)*3.2); huevo(XH,0,0,sq=.02*sin(t*3.2),brillo=k*pu*.75,color="FFD25A"); s=en(t,lu,T["b8"]+d["b8"]); pg=pregunta(t,e["preg"],rz=.42)
        if t>lu:
            for i,q in enumerate(FIJ[:16]): u=(t*.45+i/16)%1; a=i*2.4; q.location=(XH+(.8+.7*u)*cos(a),-.6+.3*sin(a),.3+2.4*u); q.scale=(1.2*k*(1-u)*min(1,u*6)+.001,)*3
        TAM.location=(2.75,-.9,0); bou(t,X,sor=.8*s,p=pose(t,[(e[4],FEL),(lu+.2,FEL),(lu+.5,ARR),(T["b8"]+.9,ARR),(T["b8"]+1.2,FEL),(T["b9"]-.1,FEL),(T["b9"]+.2,PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]),**pg); cop(t,2.0,rz=-.55+.4*ss(t,e["preg"],e["preg"]+.4),sor=.8*s,hop=.6*en(t,T["c4"],T["c4"]+d["c4"])); z=ss(t,lu,lu+1.5); z2=ss(t,e["preg"]+.2,e["fin"]+2); cama((.3,-8.4+.7*z+.6*z2,1.9),(.3,0,1.62),40)
