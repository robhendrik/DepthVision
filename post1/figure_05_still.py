from common import *
out=Path(__file__).parent/'figures'
# Still companion to figure_05.py: the completed passband in the Kx-Kz meridional plane.
# Units as in figure_05.py: Kx in units of 2 k0 NA; Kz scaled by NA as in figure_05.py.
# Lobe envelope: |Kz| <= NA*|Kx|*(1-|Kx|). Peak at |Kx| = 1/2, |Kz| = NA/4 = 0.08.
# Missing cone: the two boundary lines |Kz| = NA*|Kx| are the tangents to the lobes at the origin.
# Their angle from the Kz axis is atan(1/NA) = 72.3 degrees (half-angle of the cone).
# Frame 1000x400 px to match figure_05 (figsize 10x4 at dpi 100). Left pupil panel dropped.
NA=.32; x=np.linspace(-1,1,1201); env=NA*np.abs(x)*(1-np.abs(x))
f=plt.figure(figsize=(10,4))
a=f.add_axes([.1,.22,.87,.62])
a.set(xlim=(-1.06,1.06),ylim=(-.31,.31),aspect='equal',xlabel='Kx',ylabel='Kz',yticks=[-.08,0,.08]); a.axhline(0,color=gray,lw=.6); a.axvline(0,color=gray,lw=.6)
# complete lobes, both signs of Kz, both sides of the origin
a.fill_between(x,-env,env,color=blue,alpha=.28,lw=0); a.plot(x,env,color=blue,lw=1.2); a.plot(x,-env,color=blue,lw=1.2)
# missing cone: two boundary lines through the origin at the tangent angle
k=np.linspace(-1.2,1.2,50); a.plot(k,NA*np.abs(k),color=orange,lw=1.6,ls='--'); a.plot(k,-NA*np.abs(k),color=orange,lw=1.6,ls='--')
a.text(0,.2,'missing cone',ha='center',color=orange,fontsize=12)
# maximum axial reach, centre-to-rim configuration
a.plot([.5,.5],[-.08,.08],color=green,lw=2.6,marker='o',ms=5)
f.text(.04,.89,'Complete passband   ·   missing cone bounded by tangent lines',weight='bold',size=15)
f.text(.04,.02,'Cone half-angle from Kz axis = atan(1/NA) = 72.3°',fontsize=10)
f.savefig(out/'05_passband_still.png',dpi=100)
print('ok')
