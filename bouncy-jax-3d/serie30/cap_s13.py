def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-2.0; HX=1.0
    if t<e[2]:
        S=2.5; an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.5),(1.6,X-.3)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); up=en(t,T["b1"],e[2]+1); CASA.location=(-6.2,3.5,0) if False else (0,0,-80); bou(t,x,-.4,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,ARR)]),mira=(.14*(1-pg),.12-.3*up),dcab=(-.16*up,0,0)); chis(t,.55,.9,s=S,rz=-.08,hop=.35*en(t,T["d0"]-.1,e[2]+1),dcab=(.16,.15*sin(t*1.6),0),br=BA(.5+1.5*en(t,T["d0"]-.1,e[2]+1))); cop(t,2.95,-.5,rz=-.5,dcab=(-.28*up,0,0),hop=.5*en(t,T["c0"],T["c0"]+d["c0"])); a=1-ss(t,.1,1.4); cama((.4,-10.6,2.5),(.4,0,2.05+2.8*a),40)
    elif t<e[3]:                                             # atorado en la puerta
        S=2.0; m=e["em"]; D_3=d["b4"]; tr=[m+D_3*k for k in(.05,.42,.78)]; g=sum(math.exp(-7*(t-a))*(t>=a) for a in tr); emp_=en(t,m-.25,tr[2]+.5); CASA.location=(HX,.6,0); CASA.scale=(1+.012*g,1,1-.02*g); no=en(t,T["c1"],T["c1"]+d["c1"])
        chis(t,HX,.05-.0*g,s=S,rz=.04*sin(t*20)*g,dsq=.10*sum(reb(t-a,4,6) for a in tr),br=BA(1.35+.35*sin(t*9)*emp_,-.6),dcab=(.10,.14*sin(t*2)*(1-emp_),.12*sin(t*2.2)),boca=max(.95*hab("d",t),.14,.5*min(1,g)),ojos=.25 if g>.35 else ojo(t,.6),feliz=1-1.0*en(t,T["b5"],e[3]+1))
        kx=ss(t,T["b3"]+.4,m-.1)*(1-ss(t,T["c1"]-.3,T["c1"]+.1)); bou(t,X+.45*kx+.12*min(1,g),-.35-.35*kx,rz=.42+.45*kx,cuerpo=(.18*kx,0,0),p=pose(t,[(e[2],APR),(T["b3"]-.1,APR),(T["b3"]+.3,SEN),(m-.1,EMP),(T["c1"]-.3,EMP),(T["c1"],CAR),(T["b5"],CAR),(T["b5"]+.3,ARR)]),dcab=(-.1*kx,0,0),mira=(.14,.08)); cop(t,3.35-.75*kx-.12*min(1,g),-.55,rz=-.6-.3*kx,hop=.3*(1-kx)*en(t,T["b3"],m),br=((-1.5,.1,0),(-1.5,-.1,0)) if kx>.5 else BA(.4+1.0*no),dcab=(0,.25*sin(t*8)*no,0),rx=.0); 
        for i,q in enumerate(GOT[:6]): v=(t*1.3+i/6)%1; q.location=(-1.35+.5*sin(i*3)+.0,-.9,2.9+.5*v-1.2*v*v) if emp_>.5 else (0,0,-90); q.scale=(.7,)*3
        cama((.45,-9.3,2.25),(.45,0,1.88),40)
    elif t<e[4]:                                             # cosquillas y estornudo
        a,b_,c_=e["ach"],e["bur"],e["cos"]; w=t-b_; k=ss(w,.0,.35); S=2.0-1.0*k; CASA.location=(HX,.6,0); CASA.scale=(1,1,1+.05*reb(w,3,4)*(w>0)); cs=en(t,c_,a); in_=ss(t,a,b_-.1)*(w<0); fu=math.exp(-5*w) if w>=0 else 0; nz=(HX-.15,-1.15,2.35)
        chis(t,HX,.05-.95*k,.25*sin(pi*lo(w/.6)),s=S,rz=-.04-0*k,boca=max(.95*hab("d",t)*(w<0),.45*cs*(.6+.4*sin(t*20)),.4*in_,.95*fu,.14),ojos=(1-.7*cs)*(1-.8*in_) if w<0 else (.05 if fu>.3 else ojo(t,.6)),dcab=(.10-.35*in_+.35*fu,.10*sin(t*14)*cs,.08*sin(t*17)*cs),br=BA(1.2+.4*sin(t*16)*cs,-.6),dsq=-.05*in_+.12*fu,feliz=1)
        for i,q in enumerate(BUR):
            rq=random.Random(i*7+3); p1,p2,p3,p4=[rq.uniform(-1,1) for _ in range(4)]; u=w-.02*i
            if 0<u<3: r=(.24+.10*p4)*min(1,u*5); q.location=(HX-.1+(2.6*p2)*(1-math.exp(-2.2*u)),-1.3-.6*(1-math.exp(-2*u))+.15*p3,2.3+(1.1*p1+.1)*(1-math.exp(-2.4*u))+.35*u); q.scale=(r+.001,)*3
        s=en(t,b_,e[4]+1); pl=ss(t,T["c2"]-.1,T["c2"]+.3)*(1-ss(t,a,a+.3)); bx=ss(t,T["b8"]-.5,T["b8"])*(1-ss(t,a-.2,a+.3)); cx=2.95-.55*pl; 
        if pl>.01: PLU.location=(cx-.42-.55*bx,-1.05-.15*bx,1.25+.72*bx); PLU.rotation_euler=(0,-.75-.35*sin(t*13)*cs,0); PLU.scale=(1.6*pl+.001,)*3
        bou(t,X-.35*s,-.35,rz=.42,sor=.9*s,cuerpo=(-.12*en(t,b_,b_+.7),0,0),p=pose(t,[(e[3],PEN),(T["b6"]-.0,PEN),(T["b6"]+.2,ARR),(T["b7"]+.2,SEN),(T["b9"]-.1,SEN),(T["b9"]+.2,ARR)]),mira=(.15,.05)); cop(t,cx+.2*s,-.5,.55*bx,rz=-.6-.25*pl,sor=.8*s,br=((-2.1,.25,0),(-.4,-.4,0)) if pl>.5 else BA(.4+1.2*s),pi_=(.3*bx,.3*bx)); 
        if bx>.02: PIE.location=(cx+.05,-.5,-.38+.38*bx); PIE.scale=(.85,.9,.75)
        cama((.45,-9.0,2.2),(.45,0,1.85),40,.05*math.exp(-4*w) if w>0 else 0,t)
    else:                                                    # la puerta del arbol
        P=e["preg"]; AX=2.55; ARP.location=(AX,2.0,0); o=ss(t,e["ab"],e["ab"]+1.3)+.03*sin(t*2)*(t>e["ab"]+1.3); puerta(lo(o,0,1.1)); LZP.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.4+1.6*lo(o); X=-1.75; s=en(t,e["ab"]+.3,T["c3"]+d["c3"]); lk=ss(t,e["ab"]+.1,e["ab"]+.5)*(1-ss(t,P,P+.4)); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); pg["rz"]+=.12*lk
        bou(t,X,0,sor=.8*s,mira=(mi[0]+.1*lk,mi[1]-.04*lk),p=pose(t,[(e[4],FEL),(T["b10"],ARR),(e["ab"],ARR),(T["b11"]-.1,SEN),(P,SEN),(P+.4,PEN)]),**pg); chis(t,-.15,-.35,rz=-.35+.9*lk+.3*(1-lk)*ss(t,P,P+.4),hop=.8*en(t,T["d2"],T["d2"]+d["d2"]),sor=.4*s,dcab=(-.05,0,0)); cop(t,1.05,-.45,rz=-.45+1.1*lk+.3*(1-lk)*ss(t,P,P+.4),sor=.6*s,hop=.7*en(t,T["c3"],T["c3"]+d["c3"])); 
        if 0<t-e["ab"]<1.6: chispas(t,e["ab"]+.15,(AX-.1,.2,1.1),16,1.6,1.2,1.0)
        z=ss(t,P+.2,e["fin"]+2); cama((.5,-8.8+.9*z,2.0),(.5,0,1.78),40)
EMP=(((-1.35,.10,0),(-1.35,-.10,0)),((-.25,0,0),(-.25,0,0)))
