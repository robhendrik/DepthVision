from common import *
def draw(B):
    f=plt.figure(figsize=(10,4)); u=.24; fit=u+B/2<=.720001
    phase=5*np.pi*B*x; obj=.5+.46*np.cos(phase[:,None]-2*np.pi*B*z)
    # Ideal infinite sinusoid, 2D slit OTF proportional to inverse baseline.
    v=1+(.44*.48/B if fit else 0)*np.cos(phase)
    row(f,.19,.61,'Required pair fits' if fit else 'Upper location outside pupil   ·   no modulation',B,u,v,obj,full=True); footer(f); return f
movie(draw,'04_spatial_filter',[(b,1200 if i in (0,24,34) else 110) for i,b in enumerate(np.linspace(.48,1.16,35))])
