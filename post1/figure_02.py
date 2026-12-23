from common import *
def draw(t):
    f=plt.figure(figsize=(9,7.5)); A=1+np.cos(4*np.pi*x); B=1+np.cos(4*np.pi*x-np.pi*t)
    first=(0,blue); second=(.46*t,orange)
    for y,title,v,atoms in [(.7,'A    First atom',A,[first]),(.4,'B    Second atom',B,[second]),(.1,'C    Independent emitters   ·   intensities add',A+B,[first,second])]: row(f,y,.21,title,.8,0,v,atoms=atoms,limit=4)
    footer(f); return f
movie(draw,'02_two_atoms',[(t,1600 if t==1 else 110) for t in np.linspace(.08,1,25)])
