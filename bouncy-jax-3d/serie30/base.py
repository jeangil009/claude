# utilidades + personaje v3
import os
_s=open(os.path.join(os.path.dirname(os.path.abspath("base.py")),"../b3/bj.py")).read()
exec(_s[:_s.index("# ---------- Bouncy")])          # helpers: mat, ell, cyl, box, emp, melt...
from mathutils.bvhtree import BVHTree
def nodo(t,tipo,**k):
    n=t.nodes.new(tipo)
    for a,b in k.items(): setattr(n,a,b)
    return n
def mate(t,op,a,b=None,c=None,clamp=False):
    n=nodo(t,"ShaderNodeMath",operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: t.links.new(v,n.inputs[i])
    return n.outputs[0]
def mezcla(t,f,a,b):
    n=nodo(t,"ShaderNodeMix",data_type="RGBA"); t.links.new(f,n.inputs[0])
    for i,v in((6,a),(7,b)):
        if isinstance(v,str): n.inputs[i].default_value=lin(v)
        else: t.links.new(v,n.inputs[i])
    return n.outputs[2]
def gauss(t,xyz,p,r,absx=False):
    X,Y_,Z=xyz; x=mate(t,"ABSOLUTE",X) if absx else X
    d=None
    for v,c,q in zip((x,Y_,Z),p,r):
        e=mate(t,"POWER",mate(t,"DIVIDE",mate(t,"SUBTRACT",v,c),q),2); d=e if d is None else mate(t,"ADD",d,e)
    return mate(t,"EXPONENT",mate(t,"MULTIPLY",d,-1.0))
def piel(nombre,esc,umbral,tipo):
    m=bpy.data.materials.new(nombre); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value=.48; b.inputs["Subsurface Weight"].default_value=.22; b.inputs["Subsurface Radius"].default_value=(.10,.04,.02); b.inputs["Sheen Weight"].default_value=.25
    co=nodo(t,"ShaderNodeTexCoord"); sp=nodo(t,"ShaderNodeSeparateXYZ"); t.links.new(co.outputs["Object"],sp.inputs[0]); X,Y_,Z=sp.outputs
    no=nodo(t,"ShaderNodeTexNoise"); no.inputs["Scale"].default_value=4; t.links.new(co.outputs["Object"],no.inputs["Vector"])
    ad=nodo(t,"ShaderNodeVectorMath",operation="MULTIPLY_ADD"); t.links.new(no.outputs["Color"],ad.inputs[0]); ad.inputs[1].default_value=(.10,)*3; t.links.new(co.outputs["Object"],ad.inputs[2])
    v=nodo(t,"ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=esc; v.inputs["Randomness"].default_value=.8; t.links.new(ad.outputs[0],v.inputs["Vector"])
    man=mate(t,"MULTIPLY",mate(t,"SUBTRACT",umbral,v.outputs["Distance"]),26,clamp=True)
    if tipo=="cara": man=mate(t,"MULTIPLY",man,mate(t,"MULTIPLY",mate(t,"ADD",mate(t,"ADD",Y_,.17),mate(t,"MULTIPLY",mate(t,"SUBTRACT",Z,1.08),4.5,clamp=True)),7,clamp=True))
    c=mezcla(t,man,"FFBE3C","A8521F")
    if tipo=="cara":
        c=mezcla(t,mate(t,"MULTIPLY",gauss(t,(X,Y_,Z),(0,-.80,.36),(.34,.34,.27)),.85),c,"F9A640")
        c=mezcla(t,mate(t,"MULTIPLY",gauss(t,(X,Y_,Z),(.47,-.36,.42),(.17,.24,.14),True),.95),c,"FF5F4E")
    if tipo=="cuerpo": c=mezcla(t,mate(t,"MULTIPLY",mate(t,"SUBTRACT",gauss(t,(X,Y_,Z),(0,-.36,.52),(.26,.24,.44)),.40),7,clamp=True),c,"FFE7B8")
    t.links.new(c,b.inputs["Base Color"]); return m
def pelo(o,n,l,hijos=14,vg=None,r=.0026):
    return
    l*=.30; n=int(n*1.5)
    md=o.modifiers.new("pelo","PARTICLE_SYSTEM"); s=o.particle_systems[-1].settings; s.type="HAIR"; s.count=n; s.hair_step=3; s.hair_length=l; s.use_advanced_hair=True
    s.normal_factor=.0; s.tangent_factor=0; s.object_align_factor=(0,0,0); s.brownian_factor=.006; s.child_type="INTERPOLATED"; s.child_percent=1; s.rendered_child_count=hijos; s.roughness_1=.008; s.roughness_endpoint=.012; s.child_length=1; s.clump_factor=.25
    s.root_radius=r/.01; s.tip_radius=.15*r/.01; s.radius_scale=.01; s.render_type="PATH"; s.render_step=2; s.normal_factor=l*.55; s.object_align_factor=(0,l*.35,-l*.45); s.material=len(o.data.materials)
    if vg: o.particle_systems[-1].vertex_group_density=vg
def mechon(pts,r,m,p,tip=.08):
    c=bpy.data.curves.new("me","CURVE"); c.dimensions="3D"; c.bevel_depth=1; c.bevel_resolution=5; c.resolution_u=10; c.use_fill_caps=True; s=c.splines.new("NURBS"); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4
    for i,q in enumerate(pts): u=i/(len(pts)-1); s.points[i].co=(*q,1); s.points[i].radius=r*max(tip,(sin(pi*min(1,.28+.72*u)))**.8)
    o=bpy.data.objects.new("me",c); sc.collection.objects.link(o); c.materials.append(m); o.parent=p; return o
PC=piel("cara",3.0,.36,"cara"); PB=piel("cuerpo",3.3,.40,"cuerpo"); PM=piel("miembro",4.6,.37,"x")
MR=mat("marron","7A3E1C",.5); PZ=mat("pez","4A2614",.5); PK=mat("rosa","FF9C8F",.6); WH=mat("wh","FFFFFF",.2); PU=mat("pu","7B3BD6",.28); PD=mat("pd","4A2391",.35); WP=mat("wp","FF4FA3",.3); RD=mat("rd","FF3B5C",.3); MO=mat("mo","6B1420",.6); TG=mat("tg","FF7C86",.4); HL=mat("hl","FFFFFF",.2,em=2.2); CORD=mat("cord","FFC24A",.6); PEST=mat("pest","2A1408",.5)
M["y"]=Y=mat("yy","FFC63F",.55)
R=emp((0,0,0)); B=emp((0,0,.74),R)
torso=melt([ell((0,-.01,.34),(.345,.335,.36),Y),ell((0,.01,.68),(.25,.23,.30),Y),cyl((0,.02,.75),(0,-.02,1.42),.19,Y,r2=.15)],PB,.03,14); torso.parent=B; pelo(torso,2600,.055)
N=emp((0,-.02,1.17),B)
cara=melt([ell((0,.06,.84),(.64,.60,.60),Y),ell((0,-.08,.50),(.52,.50,.34),Y),ell((.34,-.17,.42),(.31,.33,.27),Y),ell((-.34,-.17,.42),(.31,.33,.27),Y),ell((0,-.40,.36),(.38,.36,.29),Y),ell((0,-.62,.45),(.29,.27,.19),Y),ell((0,-.42,.22),(.27,.27,.17),Y),ell((.30,-.10,.60),(.32,.36,.30),Y),ell((-.30,-.10,.60),(.32,.36,.30),Y)],PC,.028,26)
TBV=BVHTree.FromPolygons([v.co.copy() for v in cara.data.vertices],[tuple(p.vertices) for p in cara.data.polygons])
def ray(o,d=(0,1,0)): l,n,_,_=TBV.ray_cast(Vector(o),Vector(d).normalized()); return l,n
OX,OY,OZ,OR=.262,-.385,.835,.225
g=cara.vertex_groups.new(name="d")
for v in cara.data.vertices:
    c=v.co; w=1
    if (((abs(c.x)-OX)/.27)**2+((c.z-OZ)/.31)**2)<1 and c.y<-.2: w=0
    if (c.x/.27)**2+((c.z-.30)/.17)**2<1 and c.y<-.4: w=0
    if (abs(c.x)<.17 and .42<c.z<.58 and c.y<-.6): w=.35
    g.add([v.index],w,"REPLACE")
cara.parent=N; pelo(cara,4200,.05,16,"d")
# boca
def parche(m,nu=32,nv=9):
    me=bpy.data.meshes.new("p"); me.from_pydata([(0,0,0)]*((nu+1)*(nv+1)),[],[(a*(nv+1)+b,(a+1)*(nv+1)+b,(a+1)*(nv+1)+b+1,a*(nv+1)+b+1) for a in range(nu) for b in range(nv)]); me.materials.append(m)
    for f in me.polygons: f.use_smooth=True
    o=bpy.data.objects.new("p",me); sc.collection.objects.link(o); o.parent=N; return o,nu,nv
P=[parche(MO),parche(TG),parche(WH)]
def setmouth(k,ancho=1.0):
    d0=.016+.27*k; W_=.265*ancho*(1-.10*k); top=lambda u:.335+.10*u*u+.02*k; bot=lambda u:top(u)-d0*max(0,1-abs(u)**2.2)**.6
    for i,(o,nu,nv) in enumerate(P):
        for a in range(nu+1):
            u=(2*a/nu-1)*(1,.62,.70)[i]
            for b in range(nv+1):
                v=b/nv; z=top(u)+(bot(u)-top(u))*v if i==0 else (bot(u)+.50*d0*max(0,1-(u/.62)**2)**.5*(1-v) if i==1 else top(u)-.002-min(.030,.16*d0)*max(0,1-(abs(u)/.70)**4)*v)
                l,n=ray((W_*u,-3,z)); o.data.vertices[a*(nv+1)+b].co=l+n*(.008,.012,.013)[i]
        o.data.update()
setmouth(.8)
for s in(-1,1):
    l,n=ray((s*.100,-3,.535)); e=emp(l+n*.002,N); e.rotation_euler=n.to_track_quat('-Y','Z').to_euler(); ell((0,0,0),(.030,.018,.022),MR,e,(0,s*.5,0),20)
# ojos
mo=bpy.data.materials.new("ojo"); mo.use_nodes=True; t=mo.node_tree; b_=t.nodes["Principled BSDF"]; b_.inputs["Roughness"].default_value=.06; b_.inputs["Coat Weight"].default_value=1; b_.inputs["Coat Roughness"].default_value=.02
co=nodo(t,"ShaderNodeTexCoord"); se=nodo(t,"ShaderNodeSeparateXYZ"); t.links.new(co.outputs["Object"],se.inputs[0]); ang=mate(t,"ARCCOSINE",mate(t,"DIVIDE",mate(t,"MULTIPLY",se.outputs[1],-1),OR))
ra=nodo(t,"ShaderNodeValToRGB"); t.links.new(mate(t,"DIVIDE",ang,1.6),ra.inputs[0]); el=ra.color_ramp.elements; el[0].position=0; el[0].color=lin("05060C"); el[1].position=1; el[1].color=lin("FFFDF8")
for p_,c_ in((.215,"05060C"),(.235,"0F5FB8"),(.30,"1677D6"),(.36,"2FA9F0"),(.395,"0B3F86"),(.41,"0B3F86"),(.435,"FFFDF8")): e=el.new(p_); e.color=lin(c_)
ab=mate(t,"MULTIPLY",mate(t,"SUBTRACT",mate(t,"DIVIDE",se.outputs[2],-OR),.0),1.2,clamp=True); ir=mate(t,"MULTIPLY",mate(t,"LESS_THAN",ang,.60),mate(t,"GREATER_THAN",ang,.36)); 
t.links.new(mezcla(t,mate(t,"MULTIPLY",ab,ir),ra.outputs[0],"6FD6FF"),b_.inputs["Base Color"])
OJO=[];PAR=[];PAI=[];CEJ=[];EAR=[]
def tapa(p,R_,m,zmin,sup=True):
    o=ell((0,0,0),(R_,)*3,m,p,seg=48); me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.z<zmin*R_ if sup else v.co.z>-zmin*R_)],context="VERTS"); bm.to_mesh(me); bm.free(); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.016; q.offset=1; return o
LP=mat("parp","FFC043",.6)
for s in(-1,1):
    e=emp((s*OX,OY,OZ),N); e.rotation_euler=(-.05,0,s*.20); e.scale=(1,1,1.17); OJO.append(ell((0,0,0),(OR,)*3,mo,e,seg=56))
    ell((-.050,-.200,.085),(.036,.016,.040),HL,e,(-.4,0,-.3),18); ell((.048,-.212,-.060),(.017,.009,.019),HL,e,seg=14)
    lu=emp((0,0,0),e); tapa(lu,OR+.010,LP,.0); PAR.append(lu); ld=emp((0,0,0),e); tapa(ld,OR+.007,LP,.0,False); PAI.append(ld)
    for k in range(3):
        a=s*(.75+.24*k); q=Vector((sin(a),-cos(a),0))*(OR+.016); mechon([q,q*1.09+Vector((s*.006,0,.012)),q*1.13+Vector((s*.02,0,.035))],.010,PEST,lu)
    pts=[]
    for k in range(6): u=k/5; l,n=ray((s*(.15+.24*u),-3,1.215+.055*sin(pi*(.25+.65*u))-.045*u)); pts.append(l+n*.028)
    ce=emp((0,0,0),N); mechon(pts,.036,MR,ce,.35); CEJ.append(ce)
    ea=emp((s*.60,.10,.98),N); ea.rotation_euler=(0,s*1.22,s*.30); EAR.append(ea)
    o=melt([ell((0,0,.30),(.235,.075,.40),Y),ell((0,.01,.02),(.10,.08,.14),Y)],PM,.02,6); o.parent=ea; pelo(o,700,.045); ell((0,-.050,.31),(.165,.045,.31),PK,ea,seg=32)
    h=melt([cyl((0,0,0),(s*.06,.02,.42),.080,Y,r2=.058)],Y,.02,4); h.data.materials.clear(); h.data.materials.append(PM); h.parent=N; h.location=(s*.23,.05,1.28); pelo(h,300,.035); o=ell((s*.30,.07,1.745),(.112,.112,.108),MR,N,seg=32); pelo(o,300,.04)
def parpado(k,feliz=0):          # k: 1 abierto, 0 cerrado
    for l in PAR: l.rotation_euler=(-(.98*k-.12),0,0)
    for l in PAI: l.rotation_euler=(1.15*k-.70*feliz,0,0)
parpado(1)
# mechón despeinado y crin
for i,(x,a,l,c) in enumerate([(-.10,-.5,.34,.5),(.0,-.15,.42,.8),(.10,.35,.36,1.0),(.04,.1,.36,.3),(-.05,-.8,.26,.2),(.13,.8,.26,.6),(.02,.5,.30,1.3)]):
    y=-.10+.05*(i%3); z=1.335
    mechon([(x*.6,y,z),(x+a*l*.3,y-.06*c,z+l*.55),(x+a*l*.75,y-.20*c,z+l*.60),(x+a*l*1.05+.05,y-.33*c,z+l*(.62-.42*c))],.075,MR,N)
for k in range(7):
    a=.15+k*.27; p_=Vector((0,.06+.60*sin(a),.80+.57*cos(a))); d=Vector((0,sin(a+.5),cos(a+.5))); s_=(-1)**k*.05; mechon([p_,p_+d*.10+Vector((s_,0,0)),p_+d*.17+Vector((s_*1.6,0,-.05))],.07,MR,N)
for k in range(7): z=1.24-k*.12; y=.16+.10*max(0,(1.0-z)); s_=(-1)**k*.04; mechon([(0,y,z),(s_,y+.09,z+.02),(s_*1.6,y+.13,z-.08)],.062,MR,B)
CO=emp((0,.30,.26),B); mechon([(0,0,0),(0,.20,-.08),(.02,.42,-.02),(.05,.50,.16)],.036,Y,CO,.8)
for s_ in(-.05,0,.05): mechon([(.05,.50,.12),(.05+s_*1.3,.55,.26),(.05+s_*.6,.50,.42)],.085,MR,CO)
# brazos con codo y piernas
BRA=[];ANT=[];LEG=[];ROD=[]
for s in(-1,1):
    A=emp((s*.25,-.02,.82),B); BRA.append(A); o=melt([ell((0,0,0),(.115,.11,.115),Y),cyl((0,0,0),(0,0,-.27),.105,Y,r2=.088),ell((0,0,-.27),(.09,.09,.09),Y)],PM,.02,6); o.parent=A; pelo(o,420,.045)
    F=emp((0,0,-.27),A); ANT.append(F); o=melt([ell((0,0,0),(.09,.09,.09),Y),cyl((0,0,0),(0,0,-.24),.088,Y,r2=.078)],PM,.02,6); o.parent=F; pelo(o,420,.045)
    o=melt([ell((0,-.01,-.32),(.115,.105,.125),Y),ell((-s*.085,-.045,-.28),(.05,.05,.075),Y),ell((s*.03,-.02,-.41),(.055,.075,.05),Y),ell((-s*.05,-.02,-.41),(.05,.07,.05),Y)],PZ,.014,5); o.parent=F
    L=emp((s*.205,0,.22),B); LEG.append(L); o=melt([ell((0,0,.02),(.165,.17,.16),Y),cyl((0,0,0),(0,0,-.46),.140,Y,r2=.115)],PM,.022,6); o.parent=L; pelo(o,520,.045)
    F=emp((0,0,-.96),L); ROD.append(F)
    o=melt([cyl((0,.03,.32),(0,.03,.62),.178,Y),ell((0,-.13,.34),(.20,.31,.17),Y),ell((0,.05,.32),(.19,.22,.16),Y)],PU,.02,8); o.parent=F
    bpy.ops.mesh.primitive_torus_add(location=(0,.03,.62),major_radius=.165,minor_radius=.042); fin(bpy.context.object,PD,F); box((0,-.09,.205),(.36,.66,.075),PD,F,.035)
    for y in(-.31,.14):
        for x in(-.145,.145): bpy.ops.mesh.primitive_cylinder_add(radius=.108,depth=.11,location=(x,y,.108),rotation=(0,pi/2,0)); w=bpy.context.object; q=w.modifiers.new("b","BEVEL"); q.width=.032; q.segments=4; fin(w,WP,F); ell((x*1.38,y,.108),(.022,.045,.045),CORD,F,seg=16)
    for k in range(3): y=-.155-.055*(2-k)+.02; z=.425+.05*k; mechon([(-.12,y+.03,z),(0,y-.03,z+.035),(.12,y+.03,z)],.017,CORD,F,.9)
    heart((s*.19,.02,.42),.075,RD,F,(pi/2,0,s*pi/2))
