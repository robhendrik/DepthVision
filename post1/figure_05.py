from common import *
# Frequencies in units of 2 k0 NA; signed midpoint t = u/R.
NA=.32; ts=np.linspace(-1,1,65)
def draw(i):
    f=plt.figure(figsize=(10,4)); a=f.add_axes([.38,.19,.59,.66]); t=ts[i%65]; q=1-abs(t)
    image(f.add_axes([.03,.22,.21,.56]),.5+.45*np.cos(8*np.pi*q*(x[:,None]-2*NA*t*z)))
    b=f.add_axes([.25,.18,.05,.64]); b.axis('off'); b.set_ylim(-1.2,1.2); b.plot([0,0],[-1,1],lw=6,color=gray); b.scatter([0,0],[t-q,t+q],s=75,color=orange,zorder=3)
    a.set(xlim=(-1.06,1.06),ylim=(-.31,.31),aspect='equal',xlabel='Kx',ylabel='Kz',yticks=[-.08,0,.08]); a.axhline(0,color=gray,lw=.6); a.axvline(0,color=gray,lw=.6)
    for r in ts[:i+1]:
        v=np.array([-1,1])*(1-abs(r)); a.plot(v,-NA*r*v,color=blue,lw=.9)
    v=np.array([-1,1])*q; a.plot(v,-NA*t*v,color=green,lw=2.6,marker='o',ms=4)
    f.text(.04,.89,'Maximum axial reach   ·   centre to rim' if i>64 else 'Building the passband',weight='bold',size=15); f.text(.04,.075,f'B / 2R = {q:.2f}     u / R = {t:+.2f}',fontsize=10); return f
movie(draw,'05_polar_lobes',[(i,80 if i!=64 else 800) for i in range(65)]+[(65+48,2200)])
