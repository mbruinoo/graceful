# path family, p on the top slot N, gap g, h = N-g.  spare = places above the gap without a long bracket = 2N+2-3g.
# room = (largest possible sum of slots at the long brackets' lower ends) - (smallest possible), v giving j+1 of the ends.   python3 slack.py j N1 N2
import sys; j,A,B=map(int,sys.argv[1:])
for N in range(A,B+1):
    out=[]
    for g in range(1,N+1):
        sp=2*N+2-3*g; 
        if sp<0: continue
        H=[s for s in range(g,N+1)]; d=[2]*len(H); r=sp
        # spare places on the lowest slots above the gap, at most 2 each
        up=2*sum(H); i=0
        while r>0 and i<len(H): t=min(2,r); up-=t*H[i]; r-=t; i+=1
        long=sum(range(N-g+1,N+1)); have=up-long; u=max(0,g-(j+1)); low=0; s=1
        while u>0: t=min(2,u); low+=t*s; u-=t; s+=1
        if have>=low: out.append('g%d spare %d room %d'%(g,sp,have-low))
    print('nodes',N+1,'class',(N+1)%3,'|',' ; '.join(out[-3:]))
