from common import *
out=Path(__file__).parent/'figures'
# Figure 6, revised 2026-12-30. Four panels, A to D, top to bottom.
# Frequencies in FFT bins (cycles across the 512-pixel field). Kx horizontal, Kz vertical, as in figure_05.
# Passband (2D model, circular pupil normalisation as before): |Kz| <= 0.32 |Kx| (1 - |Kx|/48).
# Integer FFT bins only, so each sinusoid is periodic on the 512-pixel field and gives clean spectral spots.
# A  inside:  (9, 2)  |K| = 9.2   half-width 2.3 at Kx=9
# B  outside: (9, 3)  |K| = 9.5   half-width 2.3 at Kx=9; same Kx, steeper in depth
# C  outside: (36, 8) |K| = 36.9  A's tilt (ratio 0.22), higher frequency; half-width 2.9 at Kx=36
# D  inside:  B's pattern times a lateral carrier cos(2 pi 15 X):
#     cos(a) cos(b) = [cos(a+b) + cos(a-b)]/2. Component (24, 3) lies inside (half-width 3.8);
#     component (-6, 3) lies outside (half-width 1.7). One sideband survives, so structure returns at half amplitude.
N=512; na=.32; cutoff=48; J=np.fft.fftfreq(N)*N
Q,P=np.meshgrid(J/cutoff,J/cutoff,indexing='ij'); q=abs(Q); safe=np.maximum(q,1e-10)
def primitive(p):
    t=np.minimum(1,q+abs(p)/(na*safe)); return np.sign(p)*(np.arcsin(t)+t*np.sqrt(1-t*t)-np.arcsin(np.minimum(1,q))-q*np.sqrt(np.maximum(0,1-q*q)))/np.pi
H=primitive(P+.5/cutoff)-primitive(P-.5/cutoff); H[0,:]=0; H[0,0]=1
X,Z=np.meshgrid(np.arange(N)/N-.5,np.arange(N)/N-.5,indexing='ij')
f,axes=plt.subplots(4,3,figsize=(10,12),layout='constrained')
K=[(9,2),(9,3),(36,8)]
objs=[lambda kx,kz: .5+.46*np.cos(2*np.pi*(kx*X+kz*Z))]
def obj(j):
    if j<3:
        kx,kz=K[j]; return .5+.46*np.cos(2*np.pi*(kx*X+kz*Z))
    return .5+.46*np.cos(2*np.pi*(9*X+3*Z))*np.cos(2*np.pi*15*X)
for j,(a,b,c) in enumerate(axes):
    O=obj(j)
    F=np.fft.fft2(O); I=np.fft.ifft2(F*H).real; image(a,O); image(c,I)
    F[0,0]=0; S=np.fft.fftshift(np.log1p(abs(F))).T; b.imshow(S,origin='lower',extent=(-256.5,255.5,-256.5,255.5),cmap=cmap,aspect='auto',interpolation='nearest')
    v=np.linspace(-48,48,601); w=na*abs(v)*(1-abs(v)/48); b.fill_between(v,-w,w,color=green,alpha=.16); b.plot(v,w,v,-w,color=green,lw=.9)
    b.set(xlim=(-55,55),ylim=(-15,15),xticks=[],yticks=[],xlabel='Kx →',ylabel='Kz')
    c.images[0].set_clim(.5-.5/4,.5+.5/4)
    a.text(-.14,1.0,'ABCD'[j],transform=a.transAxes,weight='bold',fontsize=15,color='white',va='top')
for ax,t in zip(axes[0],['Object   ·   x ↑  z →','Spectrum   ·   DC omitted','Focus stack, x–z slice   ·   contrast × 4']): ax.set_title(t,fontsize=11)
f.savefig(out/'06_filtered_patterns.png',dpi=180)
print('ok')
