import sys; sys.argv=["x","s11","tt"]
open("t_s11.py","a").close(); open("cap_s11.py","a").close()
s=open("motor.py").read().split('if __name__=="__main__":')[0].replace("exec(open(\"tiempos.py\").read())","CAP='s11'; DUR=9; E={}; T={}; env=lambda q,t:0")
exec(s); sc.render.threads_mode="FIXED"; sc.render.threads=3; sc.cycles.samples=6; sc.render.resolution_x,sc.render.resolution_y=640,360
def r(n): sc.render.filepath=f"{D_}/p2_{n}.png"; bpy.ops.render.render(write_still=True)
todo(1); CASA.location=(1.2,.6,0); chis(1,1.2,1.3,0,s=2.0); bou(1,-1.9,-.6); cop(1,3.2,-.4); cama((.6,-10.5,2.4),(.6,0,2.0),40); r(1)
todo(1); ARP.location=(2.2,1.6,0); puerta(.8); bou(1,-1.4); FRS[0].location=(-.1,-.6,0); PST.location=(.7,-.8,.3); cama((.5,-9.5,2.2),(.5,0,2.0),40); r(2)
todo(1); dentro(True,1); bou(1,-1.7); cop(1,2.2); chis(1,1.2,-.3); COF.location=(0,.9,0); TAP.rotation_euler=(-1.5,0,0); flota(1,(.3,-.5,2.0)); cama((.2,-7.6,1.95),(.2,0,1.75),40); r(3)
todo(1); dentro(False); ARL.location=(2.6,1.4,0); ARL.scale=(1.2,)*3; NIA.location=(1.35,.6,2.2); RAM.location=(2.5,.7,2.2); pajarito(1,1.35,.55,2.15); TEC.location=(1.35,.6,3.15); PIE.location=(.2,-.3,0); flota(1,(-1.6,-.5,2),m=MAE); cama((.3,-7.6,1.95),(.3,0,1.9),40); r(4)
