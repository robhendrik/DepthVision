from common import *
f=plt.figure(figsize=(10,8)); phase=4*np.pi*x
for y,title,u,tilt in [(.7,'A    Centred pair',0,0),(.4,'B    Both holes shifted upwards',.27,0),(.1,'C    Same shifted pair, tilted bands',.27,1)]:
    obj=.5+.46*np.cos(phase[:,None]-2*np.pi*tilt*z)
    # Average the relative phasor over a rectangular block of unit depth.
    v=1+.46*np.sinc(u/.27-tilt)*np.cos(phase)
    row(f,y,.21,title,.8,u,v,obj)
footer(f); save(f,'03_centred_shifted_tilted')
