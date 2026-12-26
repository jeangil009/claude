def ale(t,k=1): return .5+k*.75*sin(t*30)
def polvo(t,t0,x):
    w=t-t0
    if 0<w<1.1:
        for i,q in enumerate(HUM[:10]): a=i*pi/5; v=1-math.exp(-3*w); q.location=(x+1.0*v*cos(a),-.35+.6*v*sin(a),.12+.12*v); q.scale=(.6*(1-w/1.1)*min(1,w*9)+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.75; C3=2.45; D3=.4
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.0),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); m=ss(t,1.7,2.2)*(1-ss(t,T["b2"]-.2,T["b2"]+.2)); flota(t,(.75,.3,2.45),0,.95*m,MAE); up=ss(t,T["b2"]-.1,T["b2"]+.3)
        bou(t,x,-.1,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(2.2,SEN),(T["b2"]-.1,SEN),(T["b2"]+.2,ARR)]),mira=(.14*(1-pg),.08-.15*up)); chis(t,D3+.2,-.5,rz=-.4,hop=.5*up); cop(t,C3,-.1,rz=-.5); a=1-ss(t,.1,1.4); cama((.35,-8.6,1.95),(.35,0,1.72+2.6*a),40)
    elif t<e[4]:                                             # dos caidas graciosas
        S=t>=e[3]; v,c_=(e["v2"],e["c2"]) if S else (e["v1"],e["c1"]); u=lo((t-v)/(c_-v)); H=1.55 if S else 1.0; zz=H*(sin(pi*u**.8)**.9 if 0<u<1 else 0)*(1 if t<c_ else 0); ac=en(t,v-1.2,c_,.15); w=t-c_; tum=(w>0)*(1-ss(t,c_+ (1.0 if S else 1.3),c_+(1.3 if S else 1.6))); est=en(t,c_+.05,c_+1.1,.1); vu=min(1,zz*3)
        rx_=-1.25*tum if not S else 0; chis(t,D3+.15*sin(t*7)*vu,-.35,zz+(.25*tum if not S else .34*tum),rz=-.25*(1-vu)+(.35*sin(t*5) if S else 0)*vu,rx=rx_,ry=(.35*sin(t*8)*vu+(2*pi*ss(t,c_-.55,c_) if S else 0)),alas=ale(t) if ac>.3 else .35,br=BA(.6+1.1*ac,-.3),dsq=.16*reb(w,3,5)*(w>0),ojos=.3 if est>.5 else ojo(t,.6),sor=.4*vu,dcab=(.15*tum*(not S),.3*sin(t*7)*est,0),pi_=(.5*sin(t*11)*vu,-.5*sin(t*11)*vu)); polvo(t,c_,D3)
        if est>.1:
            for i,g in enumerate(FIJ[:4]): a=t*5+i*pi/2; g.location=(D3+.55*cos(a),-.55+.4*sin(a),(1.05 if not S else 1.95)+.05*sin(a*2)); g.scale=(1.1*est,)*3
        s=en(t,c_-.3,c_+.7); al=en(t,T["b4"],T["c0"]+.3) if not S else 0; f=sin(t*9); vi=en(t,T["c2"]-.2,c_) if S else 0; P_=[(e[2],SEN),(T["b4"]-.1,SEN),(T["b4"]+.1,FEL),(c_-.4,FEL),(c_-.1,ARR),(T["b6"]-.1,CAR),(T["b6"]+.3,SEN)] if not S else [(e[3],SEN),(v,FEL),(T["b9"],ARR),(c_,ARR),(c_+.6,CAR),(T["b10"]-.1,CAR),(T["b10"]+.2,SEN),(T["b11"],SEN),(T["b11"]+.2,ARR)]
        p0=pose(t,P_); p0=mezc(p0[0],((-.2,1.5+.8*f,0),(-.2,-1.5-.8*f,0)),al),mezc(p0[1],((0,.3,0),(0,-.3,0)),al); up=.2*vu; bou(t,X,-.1,rz=.42,p=p0,mira=(.14,.14-1.0*up),dcab=(.12-.9*up,.05,0),sor=.8*s); fa=en(t,T["c0"]-.1,T["c0"]+d["c0"]) if not S else 0; cop(t,C3-.35*vi,-.1-.2*vi,rz=-.55-.2*vi,br=((-1.3+.7*sin(t*22)*vi,.1,0),(-1.3-.7*sin(t*22)*vi,-.1,0)) if vi>.3 else BA(.4+(1.4+.8*sin(t*18))*fa),sor=.6*s,dcab=(-.15*vu,0,0),hop=.4*fa)
        if vi>.2:
            for i,q in enumerate(HUM[10:14]): k=(t*2+i/4)%1; q.location=(C3-.8-1.2*k,-.6,.9+.2*sin(i*3)+.3*k); q.scale=(.35*(1-k)*vi+.001,)*3
        cama((.35,-8.4,1.95),(.35,0,1.70),40)
    else:                                                    # vuela y no sabe bajar
        v=e["v3"]; w=t-v; up=ss(t,v,v+1.3); P=e["preg"]; Bq=t>=P; ang=1.5*(t-v); r=en(t,v+.8,T["b14"]-.1,.6); xc,zc=.45,2.9; ap=ss(t,T["d3"]-.3,T["d3"]+.1); x=xc+1.35*sin(ang)*r; z=(zc+.35*sin(ang*2)*r+.12*sin(t*3))*up; y=.55-.5*cos(ang)*r*0-.3; pn=ap
        chis(t,x,y,z,rz=(.9*cos(ang)*r if pn<.5 else .15*sin(t*4)),ry=-.30*cos(ang)*r+.10*sin(t*9)*pn,alas=ale(t),br=BA(1.5+.5*sin(t*(16 if pn>.5 else 5)),-.3),pi_=(.5*sin(t*9),-.5*sin(t*9)),boca=max(.95*hab("d",t),.45 if not Bq else .25),feliz=1-1.4*pn,ojos=1 if pn>.5 else ojo(t,.6),dcab=(.25*pn,0,0),s=.95)
        if 0<w<1.6: chispas(t,v+.2,(D3,-.6,1.2),20,2.2,1.4,1.2)
        for i,q in enumerate(FIJ[:8]): 
            tt=t-.08*(i+1); 
            if up>.9 and r>.5: q.location=(xc+1.35*sin(1.5*(tt-v)),y+.3,zc+.35*sin(3*(tt-v))+.3); q.scale=(1.0*(1-i/9),)*3
        lk=lo(x/2.2,-1,1); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); q_=ss(t,P,P+.4); k=up*(1-q_); s=en(t,v+.4,T["b13"]+.8); pg["dcab"]=(-.30*k,pg["dcab"][1]+.08*k,0); pg["rz"]=pg["rz"]+.10*lk*k
        bou(t,X-.15,-.1,sor=.7*s,mira=(mi[0]+.05*k,mi[1]-.38*k),p=pose(t,[(e[4],SEN),(v+.4,ARR),(T["c3"],ARR),(T["b14"]-.1,SEN),(T["b15"]-.1,SEN),(T["b15"]+.2,CAR),(P,CAR),(P+.4,PEN)]),**pg); cop(t,C3+.1,-.1,rz=-.5+.35*q_,hop=.7*en(t,v+.4,T["b13"]+.6),sor=.6*en(t,T["c3"]-.1,T["c3"]+.8),dcab=(-.34*k,-.1*k,0)); z=ss(t,P+.2,e["fin"]+2); cama((.35,-10.2+.6*z,2.2),(.35,0,2.12),40)
