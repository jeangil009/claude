def ale(t,k=1): return .5+k*.75*sin(t*30)
SUJ=(((-1.0,.35,0),(-1.0,-.35,0)),((-.45,.2,0),(-.45,-.2,0)))
def aire(t,x,z,mie=1,**k): chis(t,x,-.1,z+.12*sin(t*3),rz=.15*sin(t*2)-.2,ry=.08*sin(t*7),alas=ale(t),br=BA(1.3+.5*sin(t*13),-.3),pi_=(.5*sin(t*9),-.5*sin(t*9)),feliz=1-1.5*mie,dcab=(.30,0,0),s=.95,**k)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.75; C3=2.4
    if t<e[2]:
        an=1-ss(t,1.3,1.6); x=kf(t,[(.1,-8.5),(1.6,X)]); b=T["b0"]; pg=(1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3))*(1-an); k=(1-pg)*(1-an); aire(t,.55,3.0,ss(t,2.6,3.2),boca=max(.95*hab("d",t),.3)); bou(t,x,-.1,rz=.42*(1-pg*.9)+.45*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"]-.1,FEL),(T["b1"]+.2,CAR),(T["b2"]-.1,CAR),(T["b2"]+.2,FEL)]),mira=(.16*(1-pg),.14-.38*k),dcab=(-.30*k,.06*k,0)); cop(t,C3,-.1,rz=-.5,dcab=(-.34*k,0,0)); a=1-ss(t,.1,1.4); cama((.35,-10.2,2.2),(.35,0,2.12+2.8*a),40)
    elif t<e[3]:                                             # la escalera no alcanza
        s0=e["sub"]; v=ss(t,e[2],e[2]+.7); u=ss(t,s0,s0+1.0)-ss(t,T["b5"]-.5,T["b5"]-.05); ESC_.location=(.62,-.30,-2.4*(1-v)); ESC_.rotation_euler=(-.06,.02*sin(t*5)*u,0); h=1.45*u; al=en(t,T["b4"]-.4,T["b5"]-.6); aire(t,.62,3.25,1,boca=max(.95*hab("d",t),.25)); pi_u=en(t,s0,s0+1.0)
        cop(t,2.2-1.55*ss(t,s0-.45,s0),-.62,h,rz=-.5+.45*u,br=((-2.7*al-.8*(1-al)+.5*sin(t*14)*pi_u,.2,0),(-2.7*al-.8*(1-al)-.5*sin(t*14)*pi_u,-.2,0)) if u>.05 else BA(.4),pi_=(.7*sin(t*14)*pi_u,-.7*sin(t*14)*pi_u),dcab=(-.30,0,0),feliz=1-1.2*al,dsq=-.08*al*abs(sin(t*6))); i5=T["b5"]
        bou(t,X,-.1,rz=.44,p=pose(t,[(e[2],SEN),(s0,FEL),(T["b4"]-.1,FEL),(T["b4"]+.1,CAR),(i5-.15,PEN),(i5+.1,ARR),(T["b6"]-.1,ARR),(T["b6"]+.2,SEN)]),mira=(.16,-.12+.2*ss(t,i5-.2,i5)),dcab=(-.18*(1-ss(t,i5-.2,i5)),.06,0),sor=.5*en(t,i5,i5+.5)); cama((.35,-10.8,2.4),(.35,0,2.30),40)
    elif t<e[4]:                                             # la manta
        c_,b1,b2,b3=e["cae"],e["b1"],e["b2"],e["b3"]; g=ss(t,T["b7"]-.3,T["b7"]+.2); H0=1.15; ZT=3.05
        if t<c_: z=ZT+.12*sin(t*3)*(1-ss(t,c_-.3,c_)); en_=0
        elif t<b1: u=(t-c_)/(b1-c_); z=ZT+(H0-ZT)*u*u; en_=0
        elif t<b2: z=H0+brinco(t,b1,1.75,b2-b1); en_=1
        elif t<b3: z=H0+brinco(t,b2,1.0,b3-b2); en_=1
        else: z=H0; en_=2
        imp=sum(.42*math.exp(-5*(t-q))*cos(14*(t-q))*(t>=q) for q in(b1,b2,b3)); pes=ss(t,b3,b3+.3)*.22; hund=.10+max(-.12,imp)+pes; en3=en_==2; zc=z-(hund-.10 if t>=b1 and (z-H0)<.02 else 0)
        x0,x1=-1.22,1.95; manta(x0+ (1-g)*1.6,x1,-.62,.98+.22*g,.98,hund+.35*(1-g),1.05,.03*sin(t*6)*(1-g)*0)
        gi=2*pi*(ss(t,b1+.1,b2-.1)); mi=1-ss(t,T["d1"]-.2,T["d1"]); fel=t>b1; chis(t,.48,-.62,(zc-.14 if t>c_ else z),rz=-.05,ry=gi if b1<t<b2 else .06*sin(t*7)*(t<c_),alas=ale(t) if t<c_ else 1.0 if not en3 else .35,br=BA(1.3+.5*sin(t*13),-.3) if t<c_ else BA(2.3 if not en3 else .9+1.0*en(t,T["b11"],e[4]+1)),pi_=(.5*sin(t*9)*(not en3),-.5*sin(t*9)*(not en3)) if not en3 else (-1.2,-1.2),feliz=1-1.5*mi,rie=.7*(b1<t<T["c2"]+.5),dcab=(.28*(1-fel),0,0),s=.95,dsq=.12*max(0,imp))
        if b3-.1<t<b3+1: chispas(t,b3,(.48,-1.0,1.6),18,2.2,1.4,.9)
        lz=lo((z-1.2)/2,0,1); bou(t,X-.05,-.62,rz=.62+.35*(1-g)*0,p=pose(t,[(e[3],SEN),(T["b7"]-.35,SEN),(T["b7"],SUJ),(T["b11"]-.1,SUJ),(T["b11"]+.2,ARR if False else SUJ)]),mira=(.14,.10-.40*lz),dcab=(-.26*lz,.08,0),sor=.6*en(t,c_,b1+.3),rie=.6*en(t,b1+.4,b3+.3),dsq=.03*max(0,imp)); cop(t,2.62+(1-g)*0,-.70,rz=-.80,br=((-1.45,.15,0),(-1.45,-.15,0)),dcab=(-.30*lz-.05,0,0),hop=.5*en(t,T["c2"],T["c2"]+d["c2"]) ,rie=.6*en(t,b1+.4,b3+.2),sor=.5*en(t,c_,b1)); cama((.40,-10.3,2.75),(.40,0,2.12),40)
    else:                                                    # vuelve la sombra, mas cerca
        w=t-e["som"]; P=e["preg"]; xs=8.8-3.0*w; sombra(xs if w>0 else 40,-.2,1.55,sin(max(0,w)*3.4)); S1.energy=2.3*(1-.55*lo(1-abs(xs)/6)*(w>0)) ; s=en(t,e["som"]+.6,T["c3"]+d["c3"]+.2); up=en(t,e["som"]+.5,P-.1); lk=lo(-xs/5,-1,1); pg=pregunta(t,P,rz=.36); mi=pg.pop("mira"); q_=ss(t,P,P+.4); pg["dcab"]=(-.28*up,pg["dcab"][1],0); pg["rz"]-=.18*(lk+1)*up
        bou(t,X+.15,sor=.9*s,mira=(mi[0]-.12*lk*up,mi[1]-.36*up),p=pose(t,[(e[4],FEL),(e["som"]+.7,FEL),(e["som"]+1.0,ARR),(T["b13"]+.8,ARR),(T["c3"]+.3,SEN),(P,SEN),(P+.4,PEN)]),**pg); a_=ss(t,e["som"]+1.0,e["som"]+1.5); chis(t,.55-.95*a_,-.45,rz=-.3-.25*a_*(1-q_)+.2*q_,sor=.8*s,dsq=.018*sin(t*36)*s,br=((-1.2,.1,0),(-1.2,-.1,0)) if a_>.5 and q_<.5 else BA(.5),dcab=(-.25*up,0,0)); cop(t,2.2,rz=-.5+.35*q_,sor=.9*s,dcab=(-.28*up,0,0),dorej=(.35*s,)*2,br=BA(1.5*s+.4,-.6)); z=ss(t,P+.2,e["fin"]+2); cama((.4,-9.0+.9*z,2.3-.3*z),(.4,0,1.62),40)
