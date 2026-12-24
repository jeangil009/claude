import mido,subprocess
m=mido.MidiFile(ticks_per_beat=500); ev=[]
P={0:105-1+0,1:12,2:9,3:45,4:48,5:73}   # se fija abajo
P={0:24,1:12,2:9,3:45,4:48,5:73}         # guitarra de nailon (ukelele), marimba, glockenspiel, pizzicato, cuerdas, flauta
V={0:88,1:100,2:70,3:62,4:42,5:74,9:62}
def n(c,t,k,d,v=90): ev.append((t,mido.Message("note_on",channel=c,note=k,velocity=v))); ev.append((t+d,mido.Message("note_off",channel=c,note=k)))
C,F,G,A=(60,64,67,72),(60,65,69,72),(59,62,67,71),(60,64,69,72)
def base(t0,b,ac,vel=70,per=True):
    for i,a in enumerate(ac):
        for q in range(4):
            t=t0+(i*4+q)*b
            for h,(dt,v) in enumerate(((0,vel),(b/2,vel-16))):
                for j,k in enumerate(a if h==0 else a[::-1]): n(0,t+dt+j*.011,k,b*.42,v)
            if per:
                n(9,t+b/2,82,.05,60)
                if q%2: n(9,t,39,.05,64)
            if q%2==0: n(3,t,a[(q//2)*2],b*.6,66)
def mel(c,t0,b,s,v=92,o=0):
    t=t0
    for k,d in s:
        if k: n(c,t,k+o,b*d*.9,v)
        t+=b*d
mel(1,.0,.24,[(72,1),(76,1),(79,1),(84,1)]); mel(5,1.0,.2,[(79,1),(78,1),(77,1),(76,2.5)],80); mel(3,1.1,.2,[(67,1),(66,1),(65,1),(64,2)],80); mel(2,2.35,.13,[(76,1),(79,1),(84,1),(88,1)])
b=.4                      # persecución 2.9 -> 9.3 = 16 pulsos
base(2.9,b,[C,F,G,C],78)
M=[(79,.5),(79,.5),(76,.5),(79,.5),(84,1),(79,1),(81,.5),(81,.5),(77,.5),(81,.5),(84,1),(81,1),(83,.5),(83,.5),(79,.5),(83,.5),(86,.5),(83,.5),(79,1),(84,.5),(86,.5),(88,.5),(91,.5),(96,1.5)]
mel(1,2.9,b,M,100); mel(2,2.9,b,M,56,12-12)
b2=.375                   # vuelo 9.4 -> 13.9 = 12 pulsos (vals)
for i,a in enumerate((C,A,F,G)):
    for q in range(3): n(0,9.4+(i*3+q)*b2,a[q+1 if q else 0],b2,64); n(2,9.4+(i*3+q+.5)*b2,a[(q+1)%4]+12,b2,58)
    for k in a[1:]: n(4,9.4+i*3*b2,k,3*b2,60)
mel(5,9.4,b2,[(84,2),(83,1),(81,2),(76,1),(77,1),(79,1),(81,1),(83,1.5)],78)
b=.4; base(16.7,b,[C,F],80); mel(1,16.7,b,[(79,.5),(79,.5),(76,.5),(79,.5),(84,1),(79,1),(81,.5),(83,.5),(84,1)],100)
for k in(60,64,67,72): n(0,18.7,k,.7,80)
n(1,18.7,84,.7,100); n(2,18.7,96,.7,70); n(9,18.7,39,.05,75)
ev.sort(key=lambda e:e[0]); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=500000))
for c in range(6): tr.append(mido.Message("program_change",channel=c,program=P[c]))
for c in V: tr.append(mido.Message("control_change",channel=c,control=7,value=V[c])); tr.append(mido.Message("control_change",channel=c,control=91,value=45))
u=0
for t,e in ev: k=int(t*1000); tr.append(e.copy(time=max(0,k-u))); u=max(u,k)
m.save("m.mid"); subprocess.run("fluidsynth -ni -g 0.7 -r 44100 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid",shell=True,capture_output=True)
