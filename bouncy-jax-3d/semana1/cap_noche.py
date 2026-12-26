CX=1.45
def zzz(t,x,y,z,a=1):
    for i,q in enumerate(ZZZ): u=(t*.42+i/3)%1; q.location=(x+.35*u+.10*sin(u*7),y,z+1.15*u); q.scale=((.26+.30*u)*a*min(1,(1-u)*5)*min(1,u*6)+.001,)*3
def encama(t,dz=0,**k): cop(t,CX,.22,.42+dz,**k)
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-.75; Z=-.70; S_=dict(pie=(-1.32,-1.32),abre=.34); CAM.location=(CX,0,0); CR.scale=(1,1,1)
    if t<e[2]:
        ab=ss(t,e["abre"],e["abre"]+.2); ce=en(t,T["b0"]+.7,e["abre"],.25); encama(t,rz=-.35,ojos=1-.95*ce if ce>.05 else oc,dcab=(0,.06*sin(t*1.6),.12*sin(t*2.2)*(t<T["b0"])),dorej=(-.25*reb(t-e["abre"],3,3),)*2,sor=.35*ab*(t<e["abre"]+.8))
        bou(t,X,0,Z,rz=.42,p=pose(t,[(T["b0"],REP),(T["b0"]+.4,PEN),(T["b1"],FEL),(T["b1"]+.5,SEN)]),mira=(.16,.16-.4*en(t,T["b1"]+.3,e[2]+1)),dcab=(-.12*en(t,T["b1"]+.3,e[2]+1),0,0),**S_); a=1-ss(t,.1,1.7); cama((.3,-8.0,1.75),(.3,0,1.35+2.4*a),40)
    elif t<e[3]:                                             # cuentan estrellas
        ps=((-1.9,-1.0,4.15),(.45,-1.0,4.75),(2.6,-1.0,4.2)); bz=ss(t,e["bz"]-.1,e["bz"]+.3)
        for i,k in enumerate(("b2","b3","b4")): w=t-T[k]-.15; s=ss(w,0,.25)*(1+.35*reb(w,2.6,3)); EST[i].location=(ps[i][0],ps[i][1],ps[i][2]+.06*sin(t*2+i)); EST[i].scale=(.40*s+.001,)*3; EST[i].rotation_euler=(0,.18*sin(t*1.6+i),.35*sin(t*1.1+i)); 
        for i,k in enumerate(("b2","b3","b4")):
            if 0<t-T[k]-.15<.8: chispas(t,T[k]+.15,ps[i],14,1.7,.5,.8)
        d_=lo((t-e[3]+1.2)/1.2); q=kf(t,[(e[2],-.3),(T["b3"],-.3),(T["b3"]+.3,.15),(T["b4"],.15),(T["b4"]+.3,.45)]); pu=(((-.12,.28,0),(-.5-.2*q,-2.35+.4*q,0)),((-.6,0,0),(-.1,0,0)))
        bou(t,X,0,Z,rz=.25+.35*q,p=pu,mira=(.10,-.32),dcab=(-.22,0,0),**S_); encama(t,rz=-.25+.5*q,dcab=(-.35,0,0),boca=max(.95*hc,.25,.75*bz*0),hop=0,ojos=oc,br=((-.4,.5,0),(-.4,-.5,0))); cama((.35,-10.4,2.0),(.35,0,2.55),38)
    elif t<e[4]:                                             # otro cuento, sed y abrazo
        ag,be,ab=e["agua"],e["bebe"],e["abz"]; s1=en(t,T["c1"]-.1,T["c1"]+.6)+en(t,T["c2"]-.1,T["c2"]+.6); hu=ss(t,ab+.1,ab+.6); da=en(t,ag,be+1.3); cu=en(t,T["b5"],T["b5"]+d["b5"]); x=X+.62*hu
        bou(t,x,-.15*hu,Z,rz=.42+.35*hu,p=pose(t,[(e[3],REP),(T["b5"],APR),(T["c2"],APR),(ag,REP),(ag+.35,DAR_),(be+1.2,DAR_),(ab,REP),(ab+.5,AB_)]),mira=(.16,.14),dcab=(.05,.09*sin(t*3)*cu+.12*hu,.0),ojos=oj if hu<.8 else .12,ris=.5*hu,cej=.4+.5*s1,**S_)
        beb=en(t,be,be+1.2,.15); encama(t,.28*abs(sin(t*2*pi*1.7))*min(1,s1),rz=-.42-.25*hu,boca=max(.95*hc,.12)*(1-beb)+.05*beb,ojos=(1-.6*beb)*oc if hu<.8 else .10,ris=.5*hu,br=((-1.25*max(beb,hu)-.35,.4-.6*max(beb,hu),0),(-1.25*max(beb,hu)-.35,-.4+.6*max(beb,hu),0)),dcab=(0,-.12*hu,0),dorej=(-.25*min(1,s1),)*2)
        if da>.02: k=ss(t,be-.35,be-.02)*(1-ss(t,be+1.2,be+1.5)); l0=girado((x,0,Z),.42,(.20,-1.0,1.20)); l1=girado((CX,.22,.42),-.42,(0,-.56,.30)); VAS.location=tuple(a+(b-a)*k for a,b in zip(l0,l1)); VAS.scale=(.85*da+.001,)*3; NIV.scale=(1,1,1-.9*ss(t,be+.1,be+1.1))
        if hu>.6:
            for i,q in enumerate(FIJ[:8]): u=(t*.6+i/8)%1; q.location=(.75+.7*sin(i*2.4),-1.0,1.7+1.2*u); q.scale=(1.1*(1-u)*u*4,)*3
        z=ss(t,ab,ab+.9); cama((.35+.1*z,-8.0+1.1*z,1.75),(.35+.1*z,0,1.35+.05*z),40)
    else:                                                    # el que se duerme es Bouncy
        do,so,ta,d2=e["dor"],e["sorp"],e["tapa"],e["dor2"]; bz=en(t,T["b7"]-.35,T["b7"]+.35); sl=ss(t,do-.2,do+1.0); cb_=.10*abs(sin((t-do)*2.6))*(1-sl)*(t>do); pb=ss(t,ta+.1,ta+.7)
        bou(t,X,0,Z,rz=.34,p=pose(t,[(e[4],REP),(T["b7"],ARR),(do,ARR),(do+.6,REP)]),boca=max(.9*bz,.8*hb,.06+.10*sl*(.5+.5*sin(t*2.6))),ojos=max(.03,(1-.6*bz)*(1-sl)),cej=.4+.4*bz-.3*sl,dcab=(.30*sl-.25*bz+.03*sl*sin(t*2.6),.22*sl,0),dsq=.025*sl*sin(t*2.6),dorej=.35*sl,mira=(.1,.1),**S_)
        if sl>.6: zzz(t,X+.55,-.6,1.75,ss(t,do+.6,do+1.2))
        s2=ss(t,d2-.3,d2+.6); sn=en(t,so,ta); encama(t,.0,rz=-.55+.2*s2,ojos=(oc if t>T["b7"] else oc)*(1-.96*s2),sor=0,boca=max(.95*hc,.12,.30*sn),dcab=(.22*s2,-.18*s2+.10*sn*sin(t*8),-.15*sn),br=((-.35-1.0*en(t,ta-.1,ta+.7),.4,0),(-.35-1.0*en(t,ta-.1,ta+.7),-.4,0)),rie=.0,dorej=(.35*s2-.15*sn,)*2)
        if t>ta: l=par_((CX-.3,-.7,1.4),(X+.12,-.62,.10),.9,pb); MA2.location=l; MA2.scale=(.3+.85*pb,.3+.85*pb,.3+.85*pb); MA2.rotation_euler=(0,(1-pb)*1.5,.30)
        fu=e["dor2"]+.5; u=lo((t-fu)/1.1); 
        if 0<u<1: EST[0].location=(-6+13*u,12,8.6-3.2*u); EST[0].scale=(.42,)*3; EST[0].rotation_euler=(0,u*9,0); estela(t,lambda q:(-6+13*lo((q-fu)/1.1),12,8.6-3.2*lo((q-fu)/1.1)),20)
        a=ss(t,d2,d2+2.4); z=en(t,do-.1,so+.2,.6); cama((.35-.4*z,-8.0+.6*z-1.8*a,1.75+.3*a),(.35-.4*z,0,1.35+.10*z+.95*a),40)
DAR_=(((-.12,.28,0),(-1.25,-.10,0)),((-.6,0,0),(-.35,0,0))); AB_=(((-.9,.30,0),(-1.2,-.75,0)),((-.7,-.5,0),(-.4,.35,0)))
def par_(a,b,h,u): return tuple(p+(q-p)*u+(4*h*u*(1-u) if i==2 else 0) for i,(p,q) in enumerate(zip(a,b)))
