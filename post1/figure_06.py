from common import *
# Circular pupil: integrate the chord at fixed midpoint imposed by Kz.
# q = Kx/(2 k0 NA), p = Kz/(2 k0 NA); weight ~ chord length / |q|.
# Average over axial FFT bins, normalizing each column integral to the 2D MTF.
# Revision 2026-12-29: row 4 is now a checkerboard with structure in x and z
# (cos(2*pi*12X) * cos(2*pi*2Z)) instead of the Siemens star.
# Its four spectral components sit at (+-12, +-2) bins, inside the lobe
# half-width at Kx=12 (about 2.9 bins), so the squares survive the imaging.
N=512; na=.32; cutoff=48; J=np.fft.fftfreq(N)*N
Q,P=np.meshgrid(J/cutoff,J/cutoff,indexing='ij'); q=abs(Q); safe=np.maximum(q,1e-10)
def primitive(p):
    t=np.minimum(1,q+abs(p)/(na*safe)); return np.sign(p)*(np.arcsin(t)+t*np.sqrt(1-t*t)-np.arcsin(np.minimum(1,q))-q*np.sqrt(np.maximum(0,1-q*q)))/np.pi
H=primitive(P+.5/cutoff)-primitive(P-.5/cutoff); H[0,:]=0; H[0,0]=1
X,Z=np.meshgrid(np.arange(N)/N-.5,np.arange(N)/N-.5,indexing='ij')
f,axes=plt.subplots(4,3,figsize=(10,12),layout='constrained')
for j,(a,b,c) in enumerate(axes):
    if j<3:
        m,n=[(12,1),(1,12),(48,4)][j]
        O=.5+.46*np.cos(2*np.pi*(m*X+n*Z))
    else:
        O=.5+.46*np.cos(2*np.pi*12*X)*np.cos(2*np.pi*2*Z)
    F=np.fft.fft2(O); I=np.fft.ifft2(F*H).real; image(a,O); image(c,I)
    F[0,0]=0; S=np.fft.fftshift(np.log1p(abs(F))).T; b.imshow(S,origin='lower',extent=(-256.5,255.5,-256.5,255.5),cmap=cmap,aspect='auto',interpolation='nearest')
    v=np.linspace(-48,48,601); w=na*abs(v)*(1-abs(v)/48); b.fill_between(v,-w,w,color=green,alpha=.16); b.plot(v,w,v,-w,color=green,lw=.9); b.set(xlim=(-55,55),ylim=(-15,15),xticks=[],yticks=[],xlabel='Kx',ylabel='Kz')
    if not j:
        for ax,t in zip((a,b,c),['Object   ·   x ↑  z →','Spectrum   ·   DC omitted','Focus stack   ·   contrast × 4']): ax.set_title(t,fontsize=11)
    c.images[0].set_clim(.5-.5/4,.5+.5/4)
save(f,'06_filtered_patterns')
