def polvo(t,x,y,n=8,k=1):
    for i,q in enumerate(HUM[:n]): u=(t*1.9+i/n)%1; q.location=(x-(.3+.9*u)*k,y+.1*sin(i*3),.12+.30*u); q.scale=(.65*(1-u)*min(1,u*8)+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E
    if t<e[2]:                                               # lo buscan y pasa rodando por detras
        X=-1.2; x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); bu=sin((t-1.6)*2.6)*en(t,1.7,e["pas"]); p=e["pas"]; v=ss(t,p+.35,p+.6); fu=ss(t,e[2]-.35,e[2]); xe=-7.5+3.1*(t-p)
        if t>p: rueda(xe,2.6,2.2*(t-p)*1.45); polvo(t,xe-.5,2.6)
        lk=lo((xe-X)/4,-1,1); bou(t,x+4*fu*fu,rz=.42*(1-an)+.6*an+.25*bu*(1-v)+(.22*lk)*v*(1-fu)+.6*fu,anda=an+fu,p=pose(t,[(1.6,FEL),(p,APR),(T["b1"]-.2,APR),(T["b1"]+.1,SEN),(T["b2"]+.5,FEL)]),sor=.7*en(t,p+.4,T["b1"]),mira=(.2*bu*(1-v)+.24*lk*v,.0),dcab=(0,.30*bu*(1-v),0)); cop(t,1.6+5*fu*fu,rz=-.3-.5*bu*(1-v)+.35*v*lk+1.2*fu,sor=.6*en(t,p+.4,T["c0"]),hop=.7*en(t,T["c0"],T["c0"]+d["c0"]),anda=fu,br=((-.9*v-.3,.6,0),(-.35,-.4,0))); a=1-ss(t,.1,1.4); cama((.2,-8.8,1.95),(.2,0,1.62+2.6*a),40)
    elif t<e["p2"]:                                          # primera pasada
        w=t-e["p1"]; xe=-6.5+4.6*w; rueda(xe,0,4.6*w*1.35,.30*abs(sin(w*4.2))); polvo(t,xe-.6,0); q=t*2*pi*1.5; bou(t,xe-2.7,.1,rz=1.05,anda=1,cuerpo=(.18,0,0),p=(((-1.35,.35,0),(-1.35,-.35,0)),((-.2,0,0),(-.2,0,0)))); cop(t,xe-5.4,-.2,rz=1.0,anda=1,br=((-1.0,.6+.5*sin(q),0),(-1.0,-.6+.5*sin(q),0))); cama((.9*sin(w*.7),-9.0,2.0),(.9*sin(w*.7),0,1.55),40)
    elif t<e[3]:                                             # Copito se sube y corre encima
        w=t-e["p2"]; m,c_=e["mon"],e["caec"]; ab=en(t,m+.2,c_,.2); xe=kf(t,[(e["p2"],6.5),(m,1.6),(m+.5,.9),(c_-.2,-.4),(e[3]+.2,-7.0)]); th=-(6.5-xe)*1.35-5*(t-m)*(t>m); th=th if t<c_ else -(6.5-xe)*1.35-5*(c_-m); h=rueda(xe,0,th,sq=0); polvo(t,xe+.6,0,8,-1); u=ss(t,m-.3,m+.2); f=ss(t,c_,c_+.45); lz=sin(t*9)*ab
        xc=(-3.2+ .0)*(1-u)+(xe)*u if t<c_ else .1+.8*f; zc=(1.1*sin(pi*u)+2*h*u) if t<c_ else 1.6*(1-f)*(1-f)+.7*sin(pi*f)*(1-f); cop(t,xc,-.05,zc,rz=(.7*(1-u)-.10),ry=.20*lz,anda=0,pi_=(.9*sin(t*22)*ab,-.9*sin(t*22)*ab),sor=.8*en(t,T["c3"]-.2,e[3]+1),br=((-.3,1.6+.6*lz,0),(-.3,-1.6+.6*lz,0)) if t>m-.2 else ((-1.1,.3,0),(-1.1,-.3,0)),dorej=(.3*lz,-.3*lz))
        if t>c_+.4: chispas(t,c_+.42,(.9,-.6,.3),14,1.6,1.8,.7)
        xb=kf(t,[(e["p2"]+.3,7.6),(e["p2"]+1.9,2.9)]); an=1-ss(t,e["p2"]+1.5,e["p2"]+1.9); bou(t,xb,.3,rz=-.42-.5*an,anda=an,p=pose(t,[(m,FEL),(T["c3"],FEL),(T["c3"]+.2,ARR)]),sor=.7*en(t,T["c3"],e[3]+1),mira=(-.18,.12)); cama((.3,-8.9,2.05),(.3,0,1.70),40)
    elif t<e[4]:                                             # rebota en el arbol y pasa entre las piernas
        a,p=e["arb"],e["pie"]; ARL.location=(2.55,.35,0); w=t-a; ARL.rotation_euler=(0,.05*reb(w,3,2.5),0); X=-1.5; xe=-6.5+(8.15)*ss(t,e["p3"],a)**1.0 if t<a else kf(t,[(a,1.65),(p,-.35),(p+.45,-1.5),(p+1.0,-5.5)]); xe=xe if t<a else xe
        zj=.55*abs(sin(pi*lo((t-a)/(p-a))*2)) if a<t<p else 0; rueda(xe,-.45 if t<a else -.45+.35*ss(t,p-.2,p+.3),(xe+6.5)*1.35 if t<a else 8.15*1.35-(1.65-xe)*1.6,zj,sq=.10*reb(w,4,5) if w>0 else 0,s=1)
        if 0<w<2.2:
            for i,q in enumerate(HOJ[:12]): u=lo((w-.05*i)/1.7); q.location=(2.55+1.1*sin(i*2.4)+.25*sin(w*4+i),-.7,2.9-2.8*u+.3*cos(i)); q.rotation_euler=(w*3+i,w*2,i)
        if w>0: chispas(t,a,(1.95,-.8,.9),14,2.0,1.8,.7)
        sa=en(t,p,p+.45,.15); bou(t,X,.1,.85*sa,rz=.40,p=pose(t,[(e[3],ARR),(a,ARR),(T["b5"],DAA),(p,DAA),(p+.2,ARR),(p+.8,ARR),(p+1.1,APR)]),abre=.08+.22*en(t,T["b5"],p+.6),sor=.8*(en(t,e["p3"]+.2,a+.3)+en(t,p,T["b6"]+.6)),mira=(.16,.22) if t<p+.3 else (0,.1),dcab=(.10*en(t,T["b5"],p),0,.35*0)); cop(t,-3.1,-.2,rz=.55,sor=.6*en(t,a,a+.6)+.7*en(t,p,p+.8),hop=.6*en(t,T["b5"],p)); cama((-.1,-9.0,2.0),(-.1,0,1.68),40,.05*math.exp(-6*w) if w>0 else 0,t)
    else:                                                    # el lago
        LX=2.2; LAGO.location=(LX+.6,-.1,.0); l,s_=e["lan"],e["spl"]; w=t-s_
        for q,x_,y_ in NEN: q.location=(LX+.6+x_,y_-.1,.03*reb(w,1.5,1.2)*(w>0)); q.rotation_euler=(0,.2*reb(w,1.5,1.2),0)
        an=1-ss(t,e[4]+.5,e[4]+1.0); X=-1.9
        if t<l: x=kf(t,[(e[4]-.6,-7.5),(e[4]+.9,-2.8+2.0),(l,-.55)]); rueda(x,-.35,(x+7.5)*1.35,ry=0) if False else rueda(x,-.35,(x+7.5)*1.35)
        elif t<s_: u=(t-l)/(s_-l); rueda(-.55+3.1*u,-.35,6.95*1.35+4.6*u,2.5*u*(1-u)*2.0)
        elif w<.35: rueda(2.55,-.35,6.95*1.35+4.6,-1.7*w/.35)
        if 0<w:
            for i,g in enumerate(GOT[:24]): a=i*2.4; v=1.4+.9*((i*7)%5)/5; vz=4.2+2.6*((i*3)%7)/7; z=.1+vz*w-5.2*w*w; g.location=(2.55+cos(a)*v*w,-.45+.5*sin(a)*v*w,z) if z>0 else (0,0,-90); g.scale=(1.7,)*3
            for i,q in enumerate(OND): u=((w*.45+i/3)%1) if w>i/3/.45 else 0; q.location=(2.55,-.35,.045); r=.3+1.9*u; q.scale=(r*(u>0)+.001,r*(u>0)+.001,max(.001,(1-u)))
            for i,q in enumerate(HUM[:7]): u=(w*.8+i/7)%1; q.location=(2.55+.25*sin(i*2.4),-.40,.05+.12*u); q.scale=(.30*u*(1-u)*4*ss(w,.8,1.3)+.001,)*3
        pg=pregunta(t,e["preg"],x=X,rz=.46); s=en(t,l+.1,s_+1.3); bou(t,X-3.4*an,0,anda=an,p=pose(t,[(e[4],FEL),(T["b7"],SEN),(T["c4"],SEN),(l+.1,ARR),(s_+1.0,ARR),(T["b8"]-.1,PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]),sor=.9*s,**pg); cop(t,-.55-3.6*an-.5*ss(t,e[4]+1.2,e[4]+1.6)*0-2.7,-.3,anda=an,rz=.55-.35*ss(t,e["preg"],e["preg"]+.4),sor=.9*s,br=((-.9,.9,0),(-.9,-.9,0)) if t>T["c4"]-.1 else ((-.35,.4,0),(-.35,-.4,0)))
        z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.35-.45*z,-9.3+1.0*z,2.15),(.35-.45*z,0,1.60),40)
DAA=(((-1.1,.55,0),(-1.1,-.55,0)),((-.3,-.2,0),(-.3,.2,0)))
