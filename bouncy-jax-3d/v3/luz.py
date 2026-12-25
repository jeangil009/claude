M["blu"]=PK
i_=_s.index("# ---------- pueblo"); j_=_s.index("# números 3D"); exec(_s[i_:j_])
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes["Background"]; tc=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); r=t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[0].color=lin("FFD9A0"); r.color_ramp.elements[1].position=.55; r.color_ramp.elements[1].color=lin("6FA8E8"); e=r.color_ramp.elements.new(.22); e.color=lin("FFC4B0")
t.links.new(tc.outputs["Generated"],sp.inputs[0]); t.links.new(sp.outputs["Z"],r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.8
def sol(e,col,rot,ang): s=bpy.data.lights.new("s","SUN"); s.energy=e; s.angle=ang; s.color=col; o=bpy.data.objects.new("s",s); sc.collection.objects.link(o); o.rotation_euler=[math.radians(q) for q in rot]; return o
sol(3.6,(1,.78,.52),(-62,0,28),.06)      # contraluz de atardecer
def area(l,e,t_,col,mira=(0,0,1.9)):
    a=bpy.data.lights.new("a","AREA"); a.energy=e; a.size=t_; a.color=col; o=bpy.data.objects.new("a",a); sc.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(mira)-Vector(l)).to_track_quat('-Z','Y').to_euler(); return o
AK=area((-3.2,-5.2,4.6),380,3.0,(1,.90,.78)); AF=area((3.6,-4.5,1.8),150,4,(1,.88,.86))
c=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",c); sc.collection.objects.link(cam); sc.camera=cam; c.lens=58; tgt=emp((0,0,1.5)); k=cam.constraints.new("TRACK_TO"); k.target=tgt; k.track_axis="TRACK_NEGATIVE_Z"; k.up_axis="UP_Y"
c.dof.use_dof=True; c.dof.focus_object=OJO[0]; c.dof.aperture_fstop=.9
sc.render.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.04; sc.render.use_persistent_data=True; sc.view_settings.view_transform="Standard"; sc.render.image_settings.file_format="PNG"; sc.cycles_curves.shape="RIBBONS"
