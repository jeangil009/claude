def cuadro(t):
    todo(t); sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.cycles.samples=12
    if t<1.5: huevo(.35,-.4,0,rz=.0); bou(t,-1.5,rz=.35,sor=.7,p=ARR,mira=(.25,.25)); cop(t,2.0,sor=.5,rz=-.6)
    else: huevo(.35,-.4,0,abre=1); chispa(.35,-.42,.42,rz=-.05,boca=.8,br=((-.3,2.2,0),(-.3,-2.2,0)),alas=1.0,cab=(-.1,.08,0)); bou(t,-1.5,rz=.35,sor=.7,p=ARR,mira=(.2,.2)); cop(t,2.2,sor=.6,rz=-.6)
    cama((.1,-7.9,1.9),(.1,0,1.55),40)
