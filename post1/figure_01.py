from common import *
from scipy.special import j0
# Paraxial Debye integral for a clear circular pupil; coordinates in wavelengths.
f,axes=plt.subplots(2,2,figsize=(10,6),gridspec_kw={'width_ratios':[1,2.4]},layout='constrained')
r,w=np.polynomial.legendre.leggauss(200); r=(r+1)/2
X=np.linspace(-10,10,501); Z=np.linspace(-280,280,981)
for (a,b),na in zip(axes,[.1,.2]):
    for t in np.linspace(-na,na,9): a.plot([-1,0,1],[t,0,-t],color=blue,lw=1)
    a.plot([-1,-1],[-na,na],lw=5,color=orange); a.set(xlim=(-1.1,1),ylim=(-.24,.24),title=f'NA = {na:.1f}'); a.axis('off')
    E=(j0(2*np.pi*na*np.outer(X,r))*r*w) @ np.exp(-1j*np.pi*na**2*np.outer(r*r,Z))
    b.imshow(abs(E)**2,extent=(-280,280,-10,10),origin='lower',aspect='auto',cmap=cmap,vmin=0,vmax=1); b.set_ylabel('x / λ')
axes[1,1].set_xlabel('z / λ'); axes[0,1].set_title('Point spread function   ·   peak normalized'); save(f,'01_psf')
