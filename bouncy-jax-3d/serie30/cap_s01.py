XH=.35; TUL=[]
for i,(x,y,c_) in enumerate(((-.75,-.55,"FF6FA8"),(-.35,-.95,"FFC93C"),(.05,-1.05,"9B7BFF"),(.45,-1.05,"FF6FA8"),(.90,-.95,"FFC93C"),(1.25,-.60,"9B7BFF"),(-.95,.25,"FFC93C"),(1.45,.10,"FF6FA8"),(-.10,.75,"FF6FA8"),(.75,.75,"9B7BFF"),(.25,-.70,"FFC93C"),(-.55,-.15,"9B7BFF"),(1.05,-.20,"FF6FA8"))):
    e=pr(); TUL.append((e,x,y,i)); cyl((0,0,0),(0,0,.95),.035,mat("tallo","3FA04A",.7),e,seg=10); ell((.16,0,.35),(.17,.03,.07),mat("tallo","3FA04A",.7),e,(0,-.7,0),14); ell((-.14,0,.28),(.15,.03,.06),mat("tallo","3FA04A",.7),e,(0,.7,0),14)
    for k in range(5): a=k*2*pi/5; ell((.09*cos(a),.09*sin(a),1.07),(.085,.085,.16),mat("tul"+c_,c_,.5,em=.05),e,(.25*sin(a),-.25*cos(a),0),16)
def flores(t,abre):                                            # abre: se apartan y dejan ver el huevo
    for e,x,y,i in TUL: d_=1+1.25*abre; e.location=(XH+x*d_ if abre else XH+x,y if y<0 else y+.4*abre,0); e.rotation_euler=(.05*sin(t*1.6+i)-(.55*abre if y<0 else 0),.06*sin(t*1.9+i*2)+.35*abre*(1 if x>.2 else -1),0); e.scale=(1.25-.25*abre,1.25-.25*abre,1.38-.38*abre-.35*abre*(y<0))
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.35; e=E; ti=lambda a:.16*reb(t-a,3.2,2.4)
    if t<e[2]:                                               # huele las flores y tropieza
        k=e["corre"]; tr=e["tro"]; w=t-tr; x=kf(t,[(.2,-7.5),(2.0,-1.9)]) if t<tr-1 else -1.9+.55*ss(t,tr-.35,tr); an=ss(t,.2,.4)*(1-ss(t,1.7,2.0)); ol=en(t,2.0,tr-.5,.35); ca=ss(w,0,.28); up=ss(w,.85,1.3)
        flores(t,0); huevo(XH,0,0,ry=ti(tr)); bou(t,x,-.35,-.25*ca*(1-up)*0,rz=.34+.55*an+.15*ol,anda=an,cuerpo=(.38*ol*(1-ca)+.75*ca*(1-up),0,0),p=pose(t,[(2,FEL),(tr-.05,FEL),(tr+.12,ARR),(tr+.9,ARR),(tr+1.3,APR)]),sor=en(t,tr,tr+1.0),mira=(.10,.12+.15*ol*(t<tr)),dcab=(.10*ol*sin(t*5),0,0),dorej=.5*reb(w))
        if w>0: chispas(t,tr,(XH-.6,-.9,.7),14,1.8,2.0,.7)
        xc=kf(t,[(k,7.5),(k+2.2,2.5)]); cop(t,xc,rz=-.48-.6*(1-ss(t,k+1.9,k+2.2)),anda=1-ss(t,k+1.9,k+2.2)); a=1-ss(t,.1,1.6); cama((.15,-9.0,1.95),(.15,0,1.65+2.7*a),40,.05*math.exp(-6*w) if w>0 else 0,t)
    elif t<e[3]:                                             # aparta las flores
        f=ss(t,e["flo"]-.1,e["flo"]+.7); flores(t,f); huevo(XH,0,0,sq=.04*reb(t-e["flo"]-.6)); 
        if t>e["flo"]+.3: chispas(t,e["flo"]+.5,(XH,-.9,1.2),20,2.6,1.2,1.1)
        bou(t,X,-.2,rz=.42,p=pose(t,[(e[2],PEN),(e["flo"]-.2,PEN),(e["flo"]+.1,SOB),(e["flo"]+.6,ARR),(T["b4"]-.2,ARR),(T["b4"]+.1,PEN)]),sor=en(t,e["flo"]+.4,T["b3"]+d["b3"]),mira=(.18,.25),dcab=(.08*(1-f),0,0)); cop(t,2.2,rz=-.52,sor=.8*en(t,e["flo"]+.5,T["c1"]+d["c1"]),hop=.8*en(t,T["c1"],T["c1"]+d["c1"])); z=ss(t,e["flo"],e["flo"]+1.0); cama((.2,-8.8+1.1*z,1.9),(.2,0,1.62),40)
    elif t<e[4]:                                             # ¿es una pelota?
        flores(t,1); p=e["pum"]; m=e["mue"]; w=t-p; sa=lo((t-e["pat"])/(p-e["pat"])) if t>e["pat"] else 0; huevo(XH,0,0,ry=.10*reb(w,4,4)+ti(m),sq=.05*reb(t-m,4,3))
        re=ss(w,0,.4); sit=re*(1-ss(t,T["b5"]+.2,T["b5"]+.6)); cop(t,2.2-1.0*sa*(1-re)+.5*re,-.1,.55*sin(pi*sa)*(w<0)+.35*sin(pi*lo(w/.4))-.12*sit,rz=-.52,sor=.7*en(t,p,p+.6)+.8*en(t,m,m+.9),pi_=(-1.3*sit,-1.3*sit) if w>0 else (-1.2*sa,-.2*sa),dcab=(0,.0,.4*sin(t*9)*en(t,T["c3"],T["c3"]+d["c3"])),dorej=(.4*reb(w),)*2)
        bou(t,X,rz=.42,sor=.8*en(t,m+.05,T["b6"]+.4),p=pose(t,[(e[3],FEL),(T["b5"],FEL),(T["b5"]+.2,CAR),(m,CAR),(m+.2,ARR),(T["b6"]+.8,ARR),(T["b6"]+1.2,PEN)]),mira=(.18,.2),dcab=(0,0,.30*sin(t*8)*en(t,T["b5"],T["b5"]+d["b5"]-.2)),dsq=.10*reb(t-m)); cama((.35,-8.3,1.9),(.35,0,1.62),40,.03*math.exp(-6*w) if w>0 else 0,t)
    else:                                                    # se mueve solo; la pregunta
        flores(t,1); m2,m3=e["mu2"],e["mu3"]; q=en(t,m2,m2+1.0,.15); br=.35*en(t,m3,e["fin"]+9,.5)*(.6+.4*sin(t*4)); huevo(XH,0,.10*abs(sin((t-m2)*9))*q+.12*max(0,reb(t-m3,2,2)),ry=.14*sin((t-m2)*18)*q+ti(m3)+ti(m3+1.2),sq=.05*q*sin(t*20),brillo=br); pg=pregunta(t,e["preg"],rz=.42)
        bou(t,X,sor=.9*en(t,m2+.1,T["b7"]+.5),p=pose(t,[(e[4],FEL),(m2+.1,ARR),(T["b7"]+.8,ARR),(T["b8"],PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]),**pg); cop(t,2.35,rz=-.52+.4*ss(t,e["preg"],e["preg"]+.4),sor=.9*en(t,m2+.1,m2+1.4)+.6*en(t,m3,m3+1.2),hop=.8*en(t,T["c4"],T["c4"]+d["c4"]),br=((-.7,.2,0),(-.7,-.2,0)) if t>T["b8"] else ((-.35,.4,0),(-.35,-.4,0)))
        z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.35-.1*z,-8.3+1.3*z,1.9-.1*z),(.35-.1*z,0,1.62-.02*z),40)
SOB=(((-1.1,.5,0),(-1.1,-.5,0)),((-.2,.4,0),(-.2,-.4,0)))
