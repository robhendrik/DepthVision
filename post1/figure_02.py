from common import *
# Revision 2026-12-29: the second atom's shift now runs past the half-period null
# to a full period (t = 2). Panel C shows the fringes returning at full relative
# visibility, at twice the mean intensity of a single atom. The intensity scale
# is fixed at 0-4 in every frame so amplitudes are directly comparable.
# The magnified-emitter marker moves at half the displayed phase scale to stay inside its box.
def draw(t):
    f=plt.figure(figsize=(9,7.5)); A=1+np.cos(4*np.pi*x); B=1+np.cos(4*np.pi*x-np.pi*t)
    first=(0,blue); second=(.23*t,orange)
    for y,title,v,atoms in [(.7,'A    First atom',A,[first]),(.4,'B    Second atom',B,[second]),(.1,'C    Independent emitters   ·   intensities add',A+B,[first,second])]: row(f,y,.21,title,.8,0,v,atoms=atoms,limit=4)
    footer(f); return f
ts=np.linspace(.08,2,40)
steps=[(t,1600 if np.isclose(t,1,atol=.03) or np.isclose(t,2) else 110) for t in ts]
movie(draw,'02_two_atoms',steps)
