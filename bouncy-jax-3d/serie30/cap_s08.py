XH=.40; S_=dict(pie=(-1.32,-1.32),abre=.34); X=-1.35; Z=-.70
def zz(t,x,y,z,a,i0=0):
    for i,q in enumerate(ZZZ): u=(t*.42+i/3)%1; q.location=(x+.35*u+.10*sin(u*7),y,z+1.0*u); q.scale=((.24+.26*u)*a*min(1,(1-u)*5)*min(1,u*6)+.001,)*3
def dorm(t,a,b): return ss(t,a,a+1.0)*(1-ss(t,b,b+.18))
def cuadro(t):
    hb,hc,r_,oj,oc=todo(t); e=E; NIDO.location=(XH,0,.02); C3=2.1
    if t<e[2]:
        huevo(XH,0,.06,ry=.03*sin(t*2),brillo=.22+.06*sin(t*3),tin=.15); x=kf(t,[(.1,-7.5),(1.6,X)]); an=1-ss(t,1.3,1.6); b=T["b0"]; pg=1-ss(t,b+d["b0"]-.1,b+d["b0"]+.3); bou(t,x,rz=.42*(1-pg*.9*(1-an))+.6*an,anda=an,p=pose(t,[(1.6,FEL),(T["b1"],FEL),(T["b1"]+.3,CAR),(T["b2"]-.1,CAR),(T["b2"]+.2,ARR)]),mira=(.12*(1-pg),.12*(1-pg))); cop(t,C3,rz=-.5,hop=.8*en(t,T["c0"],T["c0"]+d["c0"])); a=1-ss(t,.1,1.4); cama((.3,-8.6,1.95),(.3,0,1.68+2.6*a),40)
    else:
        if t<e[3]: db=dorm(t,e["d1"],e["cae"]+.35); dc=0
        elif t<e[4]: db=ss(t,e["d3"]+.2,e["d3"]+1.0); dc=dorm(t,e["d2"],T["b5"]+.7) if t<e["d3"]-.3 else ss(t,e["d3"]-.1,e["d3"]+.6)
        else: db=dorm(t,e[4]-3,e["cr2"]+.2); dc=dorm(t,e[4]-3,e["cr2"]+.3)
        cr=(0 if t<e[4] else .13*(t>=e["cr1"])+.17*(t>=e["cr2"])+.22*ss(t,e["cr3"],e["cr3"]+.5)); g=sum(math.exp(-7*(t-q))*(t>=q) for q in(e["cr1"],e["cr2"],e["cr3"])) if t>=e[4] else 0; k=en(t,e["cr2"]+.2,e["fin"]+9)
        huevo(XH,0,.06,ry=.02*sin(t*2)+.09*g*sin(t*38),sq=-.05*g,brillo=(.22+.06*sin(t*3))+.35*g+.15*k*(t>=e[4]),tin=.15,grieta=cr)
        ca=ss(t,e["cae"],e["cae"]+.22)*(1-ss(t,e["cae"]+.55,e["cae"]+.8)) if t<e[3] else 0; cab_=.10*abs(sin(t*2.2))*db*(1-ca)
        pg=pregunta(t,e["preg"],rz=.40) if t>=e[4] else dict(rz=.40,mira=(.12,.12),dcab=(0,0,0)); s=en(t,e["cr2"]+.25,T["b7"]+d["b7"]) if t>=e[4] else 0; ap=.35*en(t,T["c3"]-.2,T["b7"]+.8)*(t>=e[4])
        pg["dcab"]=(.30*db+cab_+.30*ca+pg["dcab"][0]+.10*ap,.20*db*(1-ca)+pg["dcab"][1]+.3*ap,.10*ca)
        pb=[(e[2],REP),(T["b3"],CAR),(e["d1"],CAR),(e["d1"]+.8,REP),(e["cae"]+.3,REP),(e["cae"]+.5,ARR),(T["b4"],SEN),(e[3],SEN),(T["b5"]-.2,REP),(T["b5"],SEN),(e["d3"],SEN),(e["d3"]+.6,REP),(e["cr2"]+.2,REP),(e["cr2"]+.4,ARR),(T["b6"]+.8,ARR),(T["c3"],APR),(T["b7"],ARR),(T["b7"]+.8,ARR),(T["b8"],PEN),(e["preg"],PEN),(e["preg"]+.4,APR)]
        bou(t,X+.45*ap,0,Z,p=pose(t,pb),ojos=max(.03,(1-db)*(oj if s<.4 else 1)),cej=.4-.3*db+.8*s,boca=max(.95*hb,.08+.10*db*(.5+.5*sin(t*2.6)),.6*s),dorej=.35*db,**S_,**pg)
        cop(t,C3-.25*ap,0,.08*sin(t*2.6)*0,rz=-.5+.35*(ss(t,e["preg"],e["preg"]+.4) if t>=e[4] else 0),ojos=max(.04,(1-dc)*(oc if s<.4 else 1)),dcab=(.26*dc,-.20*dc+.10*dc*sin(t*1.6),0),dorej=(.35*dc-.4*s,)*2,sor=.8*s*(1-hc),ry=.05*dc*sin(t*1.6),br=((-.9,.15,0),(-.9,-.15,0)) if e[3]<=t<e["d2"] else ((-.35,.4,0),(-.35,-.4,0)),hop=.9*en(t,T["b5"]+.75,T["c2"]+.2))
        if max(db,dc)>.6: (zz(t,X+.5,-.6,1.75,ss(db,.6,1)) if db>.6 else zz(t,C3+.35,-.6,1.45,ss(dc,.6,1)))
        a,b=(ss(t,e["cr1"]-.2,e["cr2"]),ss(t,e["preg"]+.2,e["fin"]+2)) if t>=e[4] else (0,0); cl=a*(1-ss(t,e["cr2"]+.2,e["cr2"]+.6)); cama((.3+.1*cl,-8.2+2.6*cl+.8*b,1.75-.3*cl),(.3+.1*cl,0,1.42-.35*cl),40)
