"""figures/sorting.png: one parallel step for 9 strands (as a table; as two real stages, sums tested); collecting the odd blocks"""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
col=['#d9822b','#2f7f6f','#8a5fb0'];rot=[1,0,2]        # line a (first digit) turns its last digit by rot[a]
dd={0:(1,2),1:(2,2),2:(1,1)}
f=[3*((x//3+1)%3)+(x%3+dd[rot[x//3]][0])%3 for x in range(9)];g=[0]*9
for y in range(9): a=(y//3+2)%3;g[y]=3*a+(y%3+dd[rot[a]][1])%3
for h in(f,g): assert sorted(x+h[x] for x in range(9))==list(range(4,13))
assert all(g[f[x]]==3*(x//3)+(x%3+rot[x//3])%3 for x in range(9))
fig,(u,v,z)=plt.subplots(1,3,figsize=(18,6))
for x in range(9):
    a,b=x//3,x%3;u.scatter(b,-a,s=900,color=col[a]);u.text(b,-a,str(x),color='w',ha='center',va='center',fontsize=14)
for a,t in enumerate(('each moves one place on, the last to the front','stays','each moves two places on')): u.text(2.4,-a,t,va='center',fontsize=11)
u.set_xlim(-.6,5.6);u.set_ylim(-2.7,.7);u.set_title('One step: each line of three turns in its own way',fontsize=12)
for x in range(9):
    c=col[x//3];v.plot([x,f[x],g[f[x]]],[0,-1,-2],color=c,lw=2,zorder=1)
    for i,p in enumerate((x,f[x],g[f[x]])): v.scatter(p,-i,s=300,color=c,zorder=2);v.text(p,-i,str(p),color='w',ha='center',va='center',zorder=3)
v.set_title('The same step in the weave: two stages between rows of 9.\nIn each stage the sums 4, …, 12 occur once each',fontsize=12);v.set_ylim(-2.4,.4)
for r,(P,t) in enumerate((((1,1,0),'before: blocks 0 and 1 are odd'),((0,0,0),'swap also twice in block 2: each block even'))):
    y=-r*2.2
    for i in range(3):
        z.add_patch(plt.Rectangle((i*2,y),1.5,1.5,fc='#f4e3cf' if P[i] else '#e6efec',ec='k'));z.text(i*2+.75,y+.75,'odd' if P[i] else 'even',ha='center',va='center',fontsize=13)
    z.text(0,y-.35,t,fontsize=11)
z.set_xlim(-.3,6);z.set_ylim(-2.9,1.8);z.set_title('Odd blocks: a swap in block 0 and one in block 2 together are even;\nthe same for blocks 1 and 2. So "odd" moves into block 2,\nwhere two of them cancel',fontsize=12)
[a.axis('off') for a in(u,v,z)];plt.tight_layout();plt.savefig('figures/sorting.png',dpi=110)
