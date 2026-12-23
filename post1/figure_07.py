from common import *
D=.065; R=.0015; L=20; gain=6; scale=1000
f,axes=plt.subplots(1,2,figsize=(11,4.7)); f.subplots_adjust(left=.09,right=.96,bottom=.24,top=.85,wspace=.25)
q=np.linspace(-1,1,1001); w=scale*gain*R/L*abs(q)*(1-abs(q))
for j,a in enumerate(axes):
    a.axhline(0,color=gray,lw=.7); a.axvline(0,color=gray,ls='--',lw=.8); a.axvline(.5,color='white',alpha=.4,ls=':')
    for c,col in ([(0,blue)] if not j else [(-D/2,blue),(D/2,orange)]):
        h=-scale*c*q/L; a.fill_between(q,h-w,h+w,color=col,alpha=.42); a.plot(q,h+w,q,h-w,color=col,lw=1); a.scatter(.5,-scale*c*.5/L,color=col,zorder=4)
    a.set(xlim=(-1.06,1.06),ylim=(-1.85,1.85),xlabel='Kx / lateral cutoff',title=['One pupil','Two pupils   ·   65 mm apart'][j]);
axes[0].set_ylabel('Kz / lateral cutoff  ×  1000'); axes[1].annotate('',(.5,.81),(.5,-.81),arrowprops=dict(arrowstyle='<->',color=green)); axes[1].text(.54,0,'ΔKz',color=green)
f.text(.5,.045,'3 mm pupils at 20 m   ·   axial coordinates × 1000   ·   lobe thickness widened a further × 6',ha='center',color=gray,fontsize=11); save(f,'07_crossed_lobes')
