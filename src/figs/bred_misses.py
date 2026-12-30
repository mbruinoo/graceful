"""The trees to 16 nodes that the bred rule did not label in 40,000 tries. python3 src/figs/bred_misses.py"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math
M=[('14 nodes',"0-1 0-7 0-12 1-2 1-3 1-4 1-5 1-6 7-8 7-9 7-10 7-11 12-13"),('15 nodes: one more leaf',"0-1 0-7 0-12 0-14 1-2 1-3 1-4 1-5 1-6 7-8 7-9 7-10 7-11 12-13"),('16 nodes: and one more',"0-1 0-7 0-12 0-14 0-15 1-2 1-3 1-4 1-5 1-6 7-8 7-9 7-10 7-11 12-13"),
('15 nodes: a spider',"0-1 0-4 0-7 0-10 0-13 1-2 2-3 4-5 5-6 7-8 8-9 10-11 11-12 13-14"),('16 nodes: the last leg longer',"0-1 0-4 0-7 0-10 0-13 1-2 2-3 4-5 5-6 7-8 8-9 10-11 11-12 13-14 14-15"),('16 nodes: one more leaf',"0-1 0-4 0-7 0-10 0-13 0-15 1-2 2-3 4-5 5-6 7-8 8-9 10-11 11-12 13-14")]
fig,ax=plt.subplots(2,3,figsize=(12,7.6),dpi=105); b,o,g='#5B9BD5','#F0A93B','#DDE6EE'
for i,(a,(t,s)) in enumerate(zip(ax.ravel(),M)):
    E=[tuple(map(int,e.split('-'))) for e in s.split()]; P={0:(0,0)}; K=[v for u,v in E if u==0]; C={0:g}
    ang=(dict(zip(K,(160,20,270,235,305))) if i<3 else dict(zip(K,(90+60*j for j in range(6)))) if len(K)==6 else dict(zip(K,(90+72*j for j in range(5)))))
    for v in K:
        t0=math.radians(ang[v]); P[v]=(math.cos(t0)*1.3,math.sin(t0)*1.3); q=[v]
        big=(i<3 and v==1) or (i>=3 and v in (1,4,7,10)) or (i==4 and v==13); C[v]=b if big else '#8FC98F' if i<3 and v==7 else o
        ch=[w for u,w in E if u==v]
        for j,w in enumerate(ch):
            C[w]=C[v]
            if len(ch)>1: th=t0+math.radians((j-(len(ch)-1)/2)*36); P[w]=(P[v][0]+1.15*math.cos(th),P[v][1]+1.15*math.sin(th))
            else:
                P[w]=(P[v][0]*1.85,P[v][1]*1.85)
                for u,z in E:
                    if u==w: P[z]=(P[v][0]*2.7,P[v][1]*2.7); C[z]=C[v]
    for u,v in E: a.plot(*zip(P[u],P[v]),color='#777',lw=2,zorder=1)
    for v,p in P.items(): a.scatter(*p,s=210,color=C[v],edgecolor='black',zorder=2)
    a.set_title(t,fontsize=12); a.set_aspect('equal'); a.axis('off'); a.margins(.1)
fig.suptitle('Trees the bred rule could not label.  Two star branches (5 and 4 leaves) above; equal legs of 3 nodes, in blue, below.',fontsize=13.5); fig.tight_layout(); fig.savefig('figures/bred_misses.png')
