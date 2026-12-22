# oneline.py : the explicit ready line of ((A)(())(()[])), hub of k leaves, k even, N = k + 6: hub N-1, leg N and 2, p 1, twin N-2, y N/2, hub leaves on the rest.  Checked for k = 4..400
from chk import par
def line(k):
    N=k+6; free=[s for s in range(3,N-2) if s!=N//2]; assert len(free)==k
    return '(('+'()'*k+')(())(()()))',[0,N-1]+free+[N,2,1,N-2,N//2]
bad=0
for k in range(4,401,2):
    t,x=line(k); p=par(t); m=len(p); y=m-1; N=m-1
    a=sorted(abs(x[i]-x[p[i]]) for i in range(1,m))==list(range(1,m)) and sorted(x)==list(range(m)); z=[c-(c>x[y]) for c in x]
    bad+=not(a and sorted(abs(z[i]-z[p[i]]) for i in range(1,m-1))==list(range(1,m-1)))
print('k even 4..400, wrong:',bad)
