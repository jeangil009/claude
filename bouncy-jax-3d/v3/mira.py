import sys,time; ARGS=sys.argv[:]
exec(open("base.py").read()); exec(open("luz.py").read())
D=os.getcwd()
BRA[0].rotation_euler=(-.25,.62,0); ANT[0].rotation_euler=(-.35,2.0,0); BRA[1].rotation_euler=(-.25,-.62,0); ANT[1].rotation_euler=(-.35,-2.0,0)
LEG[0].rotation_euler=(0,.10,0); LEG[1].rotation_euler=(0,-.10,0)
N.rotation_euler=(.04,.06,-.10); 
for o in OJO: o.rotation_euler=(.02,0,-.05)
sc.render.threads_mode="FIXED"; sc.render.threads=2; sc.cycles.samples=12
V={"f":((.25,-8.2,1.75),(0,0,1.62),(450,700),24),"p":((.2,-5.0,2.3),(0,0,2.16),(520,520),0),"l":((.3,-6.4,2.0),(0,0,1.9),(400,520),-55)}
for k in ARGS[1]:
    l,m_,rs,g_=V[k]; cam.location=l; tgt.location=m_; R.rotation_euler=(0,0,math.radians(g_)); sc.render.resolution_x,sc.render.resolution_y=rs; sc.render.filepath=f"{D}/v_{k}.png"; t0=time.time(); bpy.ops.render.render(write_still=True); print("SEG",k,round(time.time()-t0,1))
