XH=.35
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; X=-1.3; NIDO.location=(XH,0,.02); C3=2.1
    J=[(e["r1"],.9),(e["j1"]+.1,e["j1b"]-e["j1"]+.6),(e["j2"],1.1),(e["j3"],1.1)]; ri=sum(en(t,a,a+l,.12) for a,l in J); QG=[(e["r1"]+.7,.12),(e["j1b"]+.25,.14),(e["j2"]+.9,.14),(e["j3"]+.9,.12)]; cr=.40+sum(q for a,q in QG if t>=a); g=sum(math.exp(-7*(t-a))*(t>=a) for a,_ in QG)
    if t<e[4]: huevo(XH,0,.06+.16*abs(sin(t*11))*ri,ry=.10*sin(t*11)*ri+.07*g*sin(t*38),sq=.05*sin(t*22)*ri-.05*g,brillo=.12+.30*min(1,ri)+.3*g,color="FFD25A",tin=.1,grieta=cr)
    if g>.15 and t<e[4]: a=max(a for a,_ in QG if a<=t); chispas(t,a,(XH,-.9,1.3),14,1.8,1.8,.7)
    if t<e[2]:
        x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(e["r1"],FEL),(e["r1"]+.3,ARR),(T["b1"]-.1,ARR),(T["b1"]+.2,SEN)]),mira=(.16*(1-pg),.2*(1-pg)),sor=.8*en(t,e["r1"]+.05,T["c0"]+.8)); cop(t,C3,rz=-.5,sor=.7*en(t,e["r1"]+.05,T["c0"]),hop=.7*en(t,T["c0"],T["c0"]+d["c0"])); a=1-ss(t,.1,1.4); z=ss(t,e["r1"]-.2,e["r1"]+.5); cama((.3,-8.6+.6*z,1.9),(.3,0,1.65+2.6*a),40)
    elif t<e[3]:                                             # el chiste
        jr=en(t,e["j1"]-.05,T["b6"]-.3); pi_c=en(t,T["b3"],T["b4"]-.05); z=T["b4"]; zu=en(t,z-.1,z+d["b4"]); bou(t,X,rz=.40-.32*pi_c,p=pose(t,[(e[2],PEN),(T["b2"]+.8,PEN),(T["b3"],SEN),(T["b4"]-.3,PEN),(T["b4"]-.05,ARR),(e["j1"],ARR),(e["j1"]+.3,FEL),(T["b6"]-.1,FEL),(T["b6"]+.1,ARR)]),rie=.9*jr,dcab=(0,.15*sin(t*18)*zu,.25*sin(t*18)*zu),mira=(.14*(1-pi_c),.12)); cop(t,C3,rz=-.5,rie=.9*jr,dcab=(0,.2*en(t,T["b3"]+1.0,T["b4"]),0),sor=.6*en(t,T["b6"]-.1,e[3]+1)); cama((.3,-8.0,1.88),(.3,0,1.64),40)
    elif t<e[4]:                                             # cara graciosa y orejas
        c_,o_=e["car"],e["ore"]; ca=en(t,c_,e["j2"]+.7,.15); q=int((t-c_)/.45); oo=en(t,o_,e["j3"]+.7,.15); w=t*2*pi*2.2
        bou(t,X,rz=.40-.36*ca,p=pose(t,[(e[3],SEN),(c_-.1,SEN),(c_+.1,CAC),(e["j2"]+.7,CAC),(e["j2"]+1.0,FEL),(T["b8"]-.1,FEL),(T["b8"]+.1,ARR)]),rie=.9*en(t,o_+.4,e["j3"]+1.0),boca=(max(.95*hb,.2)*(1-ca)+(.25,.95,.1,.8)[q%4]*ca) if ca>.02 else max(.95*hb,.2,.6*en(t,o_+.4,e["j3"]+1.0)),ojos=(1,.35,1,.2)[q%4]*ca+oj*(1-ca),cej=.4+1.2*ca*(q%2),dcab=(0,.35*(1 if q%2 else -1)*ca,.2*sin(t*14)*ca),mira=(.10*(1-ca)+.30*ca*(1 if q%2 else -1),.05),dorej=.55*sin(t*16)*ca)
        cop(t,C3-.3*oo,-.15*oo,rz=-.5+.42*oo,rie=.9*en(t,c_+.3,e["j2"]+1.0),dorej=(1.0*sin(w)*oo,-1.0*sin(w)*oo),dcab=(0,.25*sin(w/2)*oo,0),hop=.6*en(t,T["c2"],T["c3"]+.8),**({"ojos":(1 if int(t*4)%2 else .2),"boca":.7} if oo>.5 else {})); cama((.3,-7.9,1.88),(.3,0,1.64),40)
    else:                                                    # la patita verde
        p=e["pat"]; w=t-p; k=ss(w,0,.35)*(1+.25*reb(w-.3,3,4)); te=en(t,e[4]+.1,p,.2); huevo(XH,0,.06,ry=.10*sin(t*40)*te+.02*sin(t*3),brillo=.2+.3*en(t,p-.3,p+1),tin=.1,grieta=.96); 
        if w>0: patita(t,XH-.02,-.585,1.05,k,en(t,p+.6,DUR+9)); 
        if w>0: chispas(t,p,(XH,-.95,1.05),16,1.8,1.8,.7)
        s=en(t,p+.05,T["c4"]+d["c4"]); pg=pregunta(t,e["preg"],rz=.42); bou(t,X,sor=.9*s,p=pose(t,[(e[4],APR),(p,APR),(p+.2,ARR),(T["b9"]+.9,ARR),(T["b9"]+1.2,SEN),(T["b10"]-.1,SEN),(T["b10"]+.2,PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]),**pg); cop(t,C3,rz=-.5+.35*ss(t,e["preg"],e["preg"]+.4),sor=.9*s,hop=.7*en(t,T["c4"],T["c4"]+d["c4"])); cl=en(t,e[4]+.1,T["b9"]+.1,.5); z=ss(t,e["preg"]+.2,e["fin"]+2); cama((.3,-8.0+2.3*cl+.8*z,1.88-.3*cl),(.3,0,1.62-.35*cl),40)
CAC=(((-.2,2.3,0),(-.2,-2.3,0)),((0,.9,0),(0,-.9,0)))
