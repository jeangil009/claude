RP=.42
def par(a,b,h,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u))
def arco(t,ps):                                               # ps: (t,(x,y,z),altura del salto que empieza ahi)
    if t<=ps[0][0]: return ps[0][1]
    for (a,p,h),(b,q,_) in zip(ps,ps[1:]):
        if t<=b: return par(p,q,h,(t-a)/(b-a))
    return ps[-1][1]
def bal(l,t,g=1,golpes=()): 
    s=sum(math.exp(-14*(t-q))*(t>=q) for q in golpes); PEL.location=l; PEL.rotation_euler=(.4,l[0]/RP*.9*g,.3); PEL.scale=(1+.22*s,1+.22*s,1-.30*s)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.2; e=E
    if t<e[2]:                                               # bota, bota... y se escapa
        x=kf(t,[(.1,-7.5),(1.7,X)]); an=1-ss(t,1.3,1.7); b0,b1=e["bota"],e["esc"]; m=girado((x,0,0),.34+.6*an,(.42,-.78,1.30)); u=((t-b0)*1.7)%1; bo=b0<t<b1; zz=RP+(1.12-RP)*(1-4*u*(1-u))
        l=(m[0],m[1],m[2]+.0) if t<=b0 else ((m[0],m[1],zz) if bo else arco(t,[(b1,(m[0],m[1],RP),2.0),(b1+.8,(1.55,-.5,RP),2.3),(b1+1.7,(4.4,-.3,RP),2.0),(b1+2.5,(7.8,0,RP),1)])); g=[b0+(i+.5)/1.7 for i in range(12) if b0+(i+.5)/1.7<b1]+[b1,b1+.8]
        ba=.5+.5*cos(2*pi*u); LL=(((-.9,.15,0),(-1.15,-.25,0)),((-.9,-.2,0),(-.35-.25*ba,0,0))); bal(l,t,1 if t>b1 else .3,g)
        se=ss(t,b1+.1,b1+.4); bou(t,x,rz=.34+.6*an,anda=an,p=pose(t,[(b0-.1,CAR),(b0,LL),(b1,LL),(b1+.3,ARR),(T["b3"],ARR),(T["b3"]+.3,SEN)]),mira=(.12,.25*bo),dcab=(.10*bo*ba,0,0),sor=.7*en(t,b1,T["b2"]+.6),dsq=.03*ba*bo)
        cop(t,1.7,hop=en(t,1.6,b0)+.8*bo,dcab=(-.25*en(t,b1,b1+.8),0,-.0+1.1*ss(t,b1+.7,b1+1.3)),dsq=.10*reb(t-b1-.8,3,4),sor=.6*en(t,b1+.3,b1+1.2)); a=1-ss(t,.1,1.4); cama((.15,-9.4,1.95),(.15,0,1.75+2.6*a+.25*ss(t,b1,b1+.5)),40)
    elif t<e[3]:                                             # Copito la persigue
        n1,n2,cb=e["n1"],e["n2"],e["cab"]; t0=e[2]; P=[(t0,(-3.0,-.2,1.2),1.0),(n1-.55,(-.6,-.2,RP),1.5),(n1+.15,(1.3,-.2,RP),1.6),(n2,(-.9,-.2,RP),2.3),(cb,(.75,-.15,1.55),1.9),(cb+.95,(4.2,0,RP),1.6),(cb+1.9,(8.5,0,RP),1)]; bal(arco(t,P),t,1,[p[0] for p in P[1:]])
        Q=[(t0,-6.0),(n1-.3,-1.7),(n1+.15,.25),(n1+.5,.3),(n2-.45,.3),(n2,-.15),(cb-.35,.75)]; xc=kf(t,Q); v=(kf(t+.05,Q)-kf(t-.05,Q))*10; an=lo(abs(v)/2); sal=sum(max(0,sin(pi*lo((t-q)/.5))) for q in(n1-.2,n2-.45)); ca=reb(t-cb,3,3.5); mr=t>cb+.05
        cop(t,xc,-.1,.55*sal,rz=-.45+(.95 if v>0 else -.35)*an,anda=an*(sal<.1),sor=.7*en(t,cb,cb+.6),dsq=.28*max(0,ca)*mr,br=((-.4-.6*sal,.4+1.7*sal,0),(-.4-.6*sal,-.4-1.7*sal,0)),dcab=(-.30*en(t,n2,cb+.3)+.0,.25*ca,0),dorej=(.5*ca,)*2,rx=.0)
        bou(t,-4.2+1.6*ss(t,t0,n1),.6,rz=.7,hop=.8,p=ARR,mira=(.15,.05)); cx=.1; cama((cx,-9.2,1.9),(cx,0,1.70),40,.04*math.exp(-6*(t-cb)) if t>cb else 0,t)
    elif t<e[4]:                                             # Bouncy: ¡yo la tengo!
        na=e["nar"]; w=t-na; xx=kf(t,[(e[3],-.6),(e[3]+.7,.25),(T["b4"]+.6,-.35),(T["b5"]+.1,.15),(na-.1,-.1)]); bu=t<na-.05; nz=girado((-.1,0,0),.10,(0,-.92,1.98)); xx=xx if bu else -.1; sit=ss(w,.35,.6)
        P=[(e[3],(-1.5,-.4,5.4),0),(na,(nz[0],nz[1]-.30,nz[2]+.12),0),(na+.75,(1.55,-1.2,RP),1.6),(na+1.35,(2.2,-1.1,RP),.45),(na+1.8,(2.6,-1.1,RP),.15),(na+2.2,(2.8,-1.1,RP),0)]; l=arco(t,P)
        if bu: u=lo((t-e[3])/(na-e[3])); l=(-1.1+1.0*u+.9*sin(u*7)*(1-u),nz[1]-.30,4.9-(4.9-nz[2]-.12)*u**2.6)
        bal(l,t,1,[na,na+.75,na+1.35]); f=reb(w,3.2,3); bou(t,xx,0,-.70*sit,rz=.10 if not bu else .12+.3*sin(t*5),ry=0,rx=-.10*en(t,na,na+.3,.1),anda=.6*bu,p=pose(t,[(e[3],ARR),(na,ARR),(na+.3,FEL),(T["b6"]-.1,FEL),(T["b6"]+.2,CAR)]),pie=(-1.32*sit,-1.32*sit) if w>0 else (.4*sin(t*9),-.4*sin(t*9)),abre=.08+.26*sit,dsq=.22*f+.14*reb(w-.55,3,4),mira=(.04,-.42) if bu else (.25*sin(t*8)*(t<T["b6"]),.20),dcab=(-.26*bu-.35*max(0,f),.16*sin(t*5)*sit,0),sor=.6*en(t,T["b5"],na+.4),dorej=.5*f)
        for i,q in enumerate(FIJ[14:19]): a=t*4.2+i*2*pi/5; q.location=(-.1+.85*cos(a),-.05+.75*sin(a),3.02+.1*sin(t*5+i)); q.scale=(2.0*sit+.01,)*3
        chispas(t,na,(nz[0],-1.3,nz[2]),12,1.8,1.5,.5) if w>0 else None
        cop(t,1.9,rz=-.55,sor=.5*en(t,na-.2,na+.6),dcab=(-.30*bu,0,0),hop=.7*bu); cama((.5,-9.0,1.95),(.5,0,1.85-.25*sit+.35*bu),39,.06*math.exp(-6*w) if w>0 else 0,t)
    else:                                                    # juntos
        su,sa,ca=e["sube"],e["sal"],e["cae"]; k1,k2=e["bonk"],e["bonk2"]; u=lo((t-su)/.5); xb=-.35; j=1.0*max(0,sin(pi*lo((t-sa-.1)/.85))); w1,w2=t-k1,t-k2; ri=ss(t,k2+.35,k2+.6)
        bou(t,xb,0,j,rz=.20,p=pose(t,[(e[4],FEL),(su,CAR),(su+.4,REP),(sa,REP),(sa+.2,ARR),(ca+.6,ARR),(ca+1,FEL)]),dsq=.10*en(t,sa-.15,sa+.1,.1)+.14*reb(t-sa-.95,3,4)+.16*reb(w2,3,4),mira=(.05,.05 if t<su or t>ca else -.35),dcab=(-.10*en(t,su,ca)+.0,0,0),rie=ri,sor=.6*(0<w2<.35))
        h=girado((xb,0,j),.20,(0,-.10,2.56)); s0=en(t,ca-.02,k1-.45,.05)
        if u<1: cop(t,1.7+(h[0]-1.7)*u,.1+(h[1]-.1)*u,h[2]*u+1.5*sin(pi*u),hop=en(t,T["b7"]+.2,su),br=((-.3,.4+1.8*(u>0),0),(-.3,-.4-1.8*(u>0),0)))
        else: cop(t,h[0],h[1],h[2]-.05*reb(t-su-.5,3,4),rz=.10,br=((-.4,2.45,0),(-.4,-2.45,0)) if t<k1-.4 else ((-.4,.6,0),(-.4,-.6,0)),pi_=(-1.0,-1.0),dcab=(-.25*en(t,su,ca+.2),0,0),rie=ri,sor=.6*(0<w1<.35),dsq=.20*reb(w1,3,4),hop=0)
        CR.scale=(1-.14*u,)*3; y0=girado((xb,0,j),.20,(0,-.30,2.56+1.78)); y1=(h[0],h[1]-.15,2.56+1.52); y2=girado((xb,0,0),.20,(.05,-.95,2.45))
        L=[(e[4],(1.3,-1.4,RP),0),(su+.1,(1.3,-1.4,RP),0),(su+.45,(1.3,-1.4,RP),3.4),(ca,(y0[0],y0[1],y0[2]),0)]
        if t<su+.45: l=(1.3,-1.4,RP+.5*abs(sin((t-e[4])*5))*0)
        elif t<ca: l=par((1.3,-1.4,RP),(xb,-.30,5.0),2.0,(t-su-.45)/(ca-su-.45))
        elif t<k1-.45: l=y0
        elif t<k1: l=par((xb,-.30,4.34),y1,.9,(t-k1+.45)/.45)
        elif t<k2: l=par(y1,y2,.55,(t-k1)/(k2-k1))
        else: l=arco(t,[(k2,y2,.5),(k2+.65,(.9,-1.4,RP),.7),(k2+1.2,(1.7,-1.4,RP),.3),(k2+1.6,(2.2,-1.4,RP),0)])
        bal(l,t,.6,[ca,k1,k2,k2+.65]); 
        if t>ca: chispas(t,ca+.05,(xb,-.9,4.0),26,3.4,1.4,1.2)
        z=ss(t,su-.1,su+.7); cama((.15-.1*z,-9.2-2.0*z,1.95+.6*z),(.15-.1*z,0,1.75+.85*z),40-2.5*z)
