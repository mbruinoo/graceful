"""Animation of the loop move (src/pdstep/WRITEUP.md section 1) on an 8-node graceful line.
Run: python3 loop_anim.py   (needs matplotlib, Pillow) -> loop.gif
Hub on slot 0. Each other node c has one bracket towards the hub; its length is pi(c).
Re-hanging every node of one loop of pi straight onto the hub keeps the line graceful."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, io
from PIL import Image
n=8
par0={1:4,2:7,3:2,4:6,5:1,6:0,7:0}
def lens(par): return sorted(abs(c-p) for c,p in par.items())
assert lens(par0)==list(range(1,n))
INK='#222';GREY='#9aa0a6';A='#d1495b';B='#2a7fb8'
def draw(par,col,title,sub,note=None):
    # par: c -> parent position (float allowed while moving); col: c -> colour
    fig,ax=plt.subplots(figsize=(8,4.4),dpi=110)
    for c,p in par.items():
        lo,hi=sorted((c,p)); r=(hi-lo)/2; t=np.linspace(0,np.pi,60); k=col.get(c,INK)
        ax.plot(lo+r-r*np.cos(t),0.6*r*np.sin(t),color=k,lw=2.4 if c in col else 1.4)
        if abs(2*r-round(2*r))<1e-6:
            ax.text(lo+r,0.6*r+0.1,str(int(round(2*r))),ha='center',va='bottom',fontsize=10,color=k,weight='bold' if c in col else 'normal')
    for x in range(n):
        ax.plot([x],[0],'o',ms=13,color=col.get(x,INK),zorder=3)
        ax.text(x,-0.45,str(x),ha='center',va='top',fontsize=11,color=col.get(x,GREY))
    ax.text(0,-1.0,'hub',ha='center',fontsize=9,color=GREY)
    if note: ax.text(7.6,-1.25,note,ha='right',fontsize=10.5,color='#444',family='monospace')
    ax.set_xlim(-0.8,7.8);ax.set_ylim(-1.6,4.1);ax.axis('off')
    ax.text(-0.6,4.0,title,fontsize=14,color=INK,va='top',weight='bold')
    ax.text(-0.6,3.5,sub,fontsize=10.5,color='#555',va='top')
    buf=io.BytesIO();fig.savefig(buf,format='png',facecolor='white');plt.close(fig);buf.seek(0)
    return Image.open(buf).convert('P',palette=Image.ADAPTIVE)
F=[];D=[]
def hold(im,ms): F.append(im);D.append(ms)
def move(par,loop,k,name):
    col={c:k for c in loop}
    chain=' -> '.join(str(c) for c in loop)+' -> '+str(loop[0])
    table='node:    '+'  '.join(str(c) for c in loop)+'\nbracket: '+'  '.join(str(abs(c-par[c])) for c in loop)
    hold(draw(par,col,'A loop: '+chain,"each coloured node's bracket has the length of the next node's number",table),3200)
    for t in np.linspace(0,1,10)[1:]:
        q=dict(par)
        for c in loop: q[c]=par[c]*(1-t)
        hold(draw(q,col,'Re-hang the loop on the hub','swing each coloured bracket over to node 0…'),90)
    new=dict(par)
    for c in loop: new[c]=0
    assert lens(new)==list(range(1,n))
    table='node:    '+'  '.join(str(c) for c in loop)+'\nbracket: '+'  '.join(str(c) for c in loop)
    hold(draw(new,col,'Still graceful','the same lengths, traded among the loop: every length 1…7 is still used once',table),3200)
    return new
hold(draw(par0,{}, 'A graceful numbering: 8 nodes','hub at 0; bracket lengths 1…7, each once'),2400)
p=move(par0,[2,5,4],A,'a')
p=move(p,[1,3],B,'b')
hold(draw(p,{},'All loops folded: a star','run it backwards and the tree grows from a star, one loop at a time'),3200)
F[0].save('loop.gif',save_all=True,append_images=F[1:],duration=D,loop=0)
