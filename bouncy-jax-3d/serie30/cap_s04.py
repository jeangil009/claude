XH=.35
def zzz(t,x,y,z,a=1):
    for i,q in enumerate(ZZZ): u=(t*.42+i/3)%1; q.location=(x+.35*u+.10*sin(u*7),y,z+1.0*u); q.scale=((.24+.26*u)*a*min(1,(1-u)*5)*min(1,u*6)+.001,)*3
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); X=-1.3; e=E; pu=.85+.15*sin(t*3.2)
    if t<e[2]:
        az=ss(t,e["azul"],e["azul"]+.6); huevo(XH,0,0,ry=.02*sin(t*2),sq=.03*sin(t*2.0)*az+.05*az,brillo=(.45*(1-az)+.65*az)*pu,color="FFD25A" if az<.5 else "4F9BFF",tin=.75*az*(az>=.5)); x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3)
        bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(e["azul"]+.2,FEL),(e["azul"]+.5,ARR),(T["b2"]-.1,ARR),(T["b2"]+.2,PEN),(T["c0"],PEN),(T["c0"]+.4,FEL)]),mira=(.16*(1-pg),.2*(1-pg)),sor=.6*en(t,e["azul"]+.1,T["b1"]+.5),tri=.5*en(t,T["b2"],T["c0"]+.2)); cop(t,2.1,rz=-.5,sor=.5*en(t,e["azul"]+.1,T["b1"]+.5),hop=.9*en(t,T["c0"],T["c0"]+d["c0"])); a=1-ss(t,.1,1.4); z=ss(t,e["azul"],e["azul"]+.8); cama((.3,-8.6+.7*z,1.9),(.3,0,1.62+2.6*a),40)
    elif t<e[3]:                                             # el baile
        b,a=e["bai"],e["ama"]; on=en(t,b,a+.1,.15); w=t-b; am=ss(t,a,a+.4); sw=sin(2*pi*w/.8); BA=(((-.2,1.2+1.3*(sw>0),0),(-.2,-1.2-1.3*(sw<=0),0)),((-.1,.6,0),(-.1,-.6,0))); gi=2*pi*ss(t,a-.95,a-.1)
        huevo(XH,0,.22*abs(sin((t-a)*6))*en(t,a,e[3]+1),ry=.12*sin((t-a)*6)*en(t,a,e[3]+1),sq=.05*(1-am),brillo=(.65+.15*am)*pu,color="4F9BFF" if am<.5 else "FFD22E",tin=.75*(abs(am-.5)*2))
        if t>a: chispas(t,a+.05,(XH,-.9,1.2),22,2.6,1.2,1.1)
        bou(t,X,0,.20*abs(sw)*on,rz=.36+gi+.25*sw*on*(gi<.05),p=pose(t,[(e[2],FEL),(T["b3"],SEN),(b-.1,FEL)]) if t<b else (BA if on>.5 else pose(t,[(a+.1,ARR),(T["b4"]+.8,ARR),(T["b5"],APR),(T["b5"]+.6,ARR)])),dcab=(0,.22*sw*on,.18*sw*on),sor=.7*en(t,a+.1,T["b5"]+.5),**({"boca":.6} if on>.5 else {})); cop(t,2.1,rz=-.5,hop=.8*en(t,a+.2,e[3]+1),rie=.8*en(t,b+.7,a)); cama((.3,-8.0,1.9),(.3,0,1.68),40)
    elif t<e[4]:                                             # cosquillas... demasiadas
        c_,r1=e["cos"],e["rojo"]; on=en(t,c_,r1-.15); k=ss(t,r1,r1+.35); cal=ss(t,e["cal"],e["cal"]+.7); w=t-r1; ti=on*sin(t*26)*.05*(1+1.6*ss(t,c_+.6,r1)); huevo(XH,0,.05*on*abs(sin(t*13)),ry=ti+.04*sin(t*50)*k*(1-cal),sq=-.07*k*(1-cal)+.06*reb(w,4,4),s=1+.10*k*(1-cal),brillo=.75*pu,color="FFD22E" if k<.5 or cal>.5 else "FF4A3D",tin=.75*(abs(k-.5)*2)*(1 if cal==0 else abs(cal-.5)*2))
        if k>0 and cal<.9:
            for i,q in enumerate(HUM[:8]): u=(w*1.1+i/8)%1; s_=-1 if i%2 else 1; q.location=(XH+s_*(.25+1.0*u),-.05,1.55+.7*u); q.scale=(.55*u*(1-u)*4*(1-cal)*k+.001,)*3
        re=ss(w,0,.35); cop(t,1.42+.25*sin(t*3)*0+.75*re,-.15,.55*sin(pi*lo(w/.4))*(w>0),rz=-.62,br=((-1.3+.35*sin(t*24),.15,0),(-1.3-.35*sin(t*24),-.15,0)) if on>.4 else ((-.5,.8,0),(-.5,-.8,0)),rie=.9*en(t,T["c2"]-.1,T["c2"]+d["c2"]),sor=.9*en(t,r1,T["b8"]),tri=.4*en(t,T["b8"],e["cal"]))
        bou(t,X-.12*re*(1-cal),rz=.42,p=pose(t,[(e[3],FEL),(T["c2"],CAR),(r1,CAR),(r1+.2,ARR),(T["b7"]+.7,ARR),(T["b8"]-.1,APR)]),rie=.7*en(t,T["c2"],r1-.1),sor=.9*en(t,r1,T["b7"]+.7),tri=.6*en(t,T["b8"],e["cal"]),mira=(.16,.16),dcab=(.16*en(t,T["b8"],e["cal"]+.3),0,0)); cama((.3,-7.8,1.85),(.3,0,1.62),40,.05*math.exp(-5*w) if w>0 else 0,t)
    else:                                                    # a dormir... y desaparece
        Z=-.70; S_=dict(pie=(-1.32,-1.32),abre=.34); do,mu,id_=e["dor"],e["mue"],e["ido"]; B5=t>=e[5]; de=ss(t,e["des"],e["des"]+.25) if B5 else 0; wc=ss(t,e[5]+.15,e[5]+.4) if B5 else 0; sl=ss(t,do-.1,do+.8)*(1-de); sc_=ss(t,do+.1,do+.9)*(1-wc); u=max(0,(t-mu-.9)/(id_-mu-.9)); a_=4.6*u*u
        xh=XH; r0=en(t,mu,mu+.9,.1); 
        if not B5 and u<=0: huevo(xh,0,0,ry=.22*sin((t-mu)*7)*r0,brillo=.40*pu,color="FFD25A",tin=.2)
        elif not B5: rueda(xh+a_*1.25,-.1*0,a_*1.9,brillo=.40*pu,color="FFD25A",tin=.2)
        pg=pregunta(t,e["preg"],rz=.34); pg["dcab"]=(.30*sl+.03*sl*sin(t*2.6)+pg["dcab"][0],.2*sl+pg["dcab"][1]+.35*sin((t-T["b10"])*5)*en(t,T["b10"]+.3,T["b11"]) ,0); s=en(t,e["des"]+.05,T["b11"]+d["b11"]) if B5 else 0
        bou(t,X,0,Z,p=pose(t,[(e[4],REP),(T["b9"],SEN),(T["c3"],REP),(e["des"],REP),(e["des"]+.2,ARR),(T["b10"]+.7,ARR),(T["b11"],APR)]),ojos=max(.03,oj*(1-sl)),sor=0,cej=.4-.3*sl+.8*s,boca=max(.95*hb,.08,.6*s),dorej=.35*sl,**S_,**pg)
        sv=en(t,T["c4"]-.1,T["c4"]+d["c4"]) if B5 else 0; cop(t,2.0-.9*ss(t,e[5]+.3,e[5]+.6)*(B5)*(1-ss(t,e["des"]+.1,e["des"]+.5)),.0,0,rz=-.45-.5*sv,ojos=oc*(1-.96*sc_),dcab=(.24*sc_,-.18*sc_,0),dorej=(.35*sc_,)*2,sor=.0,boca=max(.95*hc,.10),br=((-1.2-.25*sin(t*22),.1,0),(-1.2+.25*sin(t*22),-.1,0)) if sv>.3 else ((-.35,.4,0),(-.35,-.4,0)))
        if sl>.6: zzz(t,X+.5,-.6,1.75,ss(sl,.6,1))
        z=ss(t,do,mu); 
        if B5: z2=ss(t,e["preg"]+.2,e["fin"]+2); cama((.3-.25*z2,-8.0+.9*z2,1.75),(.3-.25*z2,0,1.38),40)
        else: cama((.3,-8.2,1.75),(.3,0,1.40+.05*z),40)
