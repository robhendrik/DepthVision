import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from PIL import Image
out=Path(__file__).parent/'figures'; out.mkdir(exist_ok=True)
bg='#091421'; blue='#62caff'; orange='#ffac55'; green='#65e2ad'; gray='#90a8bd'
cmap=mpl.colors.LinearSegmentedColormap.from_list('light',[bg,'#11548b',blue,'#d7f6ff'],512)
mpl.rcParams.update({'figure.facecolor':bg,'axes.facecolor':bg,'text.color':'white','axes.labelcolor':'white','axes.edgecolor':gray,'xtick.color':gray,'ytick.color':gray,'font.size':12,'axes.spines.top':False,'axes.spines.right':False})
def save(f,name): f.savefig(out/(name+'.png'),dpi=180); plt.close(f)
def movie(draw,name,steps):
    frames=[]; times=[]
    for arg,ms in steps:
        f=draw(arg); f.canvas.draw(); im=Image.fromarray(np.asarray(f.canvas.buffer_rgba())).convert('RGB'); frames.append(im.quantize(256,dither=Image.Dither.NONE)); times.append(ms); plt.close(f)
    frames[0].save(out/(name+'.gif'),save_all=True,append_images=frames[1:],duration=times,loop=0,optimize=False)
def image(ax,v,hi=1):
    ax.imshow(v,origin='lower',aspect='auto',cmap=cmap,vmin=0,vmax=hi,interpolation='bilinear'); ax.set_axis_off()
def row(f,y,h,title,B,u,v,obj=None,full=False,atoms=None,limit=2):
    f.text(.045,y+h+.021,title,fontsize=13,weight='bold')
    ax=f.add_axes([.045,y,.31,h]); ax.set(xlim=(0,1),ylim=(-1,1)); ax.axis('off')
    if atoms is None: ax.imshow(obj,extent=(0,1,-1,1),origin='lower',aspect='auto',cmap=cmap,vmin=0,vmax=1)
    else:
        ax.plot([.1,.9,.9,.1,.1],[-.85,-.85,.85,.85,-.85],color=gray,lw=.8); ax.text(.5,.62,'Magnified emitters',ha='center',fontsize=10)
        for p,c in atoms: ax.scatter(.5,p,s=85,color=c)
    a=f.add_axes([.355,y,.355,h]); a.set(xlim=(0,1),ylim=(-1,1)); a.axis('off'); a.axhline(0,color=gray,ls='--',lw=.8)
    for lo,hi in [(-1,-.72),(.72,1)] if full else [(-1,1)]: a.plot([.46]*2,[lo,hi],lw=6,color=gray)
    a.plot([.46,.46],[-.72,.72],marker='_',ms=17,color=gray,lw=0)
    for p in (u-B/2,u+B/2): a.scatter(.46,p,s=60,color=orange,marker='o' if abs(p)<=.720001 else 'x',zorder=4)
    image(f.add_axes([.71,y,.059,h]),np.repeat(v[:,None],10,axis=1),limit)
    a=f.add_axes([.78,y,.18,h]); a.plot(v,np.linspace(-1,1,len(v)),color=blue,lw=2); a.set(xlim=(-.05,limit+.05),ylim=(-1,1),yticks=[],xticks=[0,limit]); a.tick_params(labelsize=9)
def footer(f):
    for x,t in [(.2,'Object   ·   x ↑   z →'),(.518,'Pupil'),(.74,'Screen'),(.875,'Intensity')]: f.text(x,.025,t,ha='center',color=gray,fontsize=10)
x=np.linspace(-1,1,700); z=np.linspace(-.5,.5,500)
