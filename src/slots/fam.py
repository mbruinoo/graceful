# fam.py : one crowded node with L leaves in small fixed branches; exact slot sets against balance as L grows
import subprocess,sys
from balance import *
def sets(ms,lim='30000000'):
    I=[];R={}
    for i,m in enumerate(ms):
        p=par(m);c=[0]*len(p)
        for u in range(1,len(p)): c[u]=1-c[p[u]]
        f=c.count(0);R[i]=[m,f,['?']*f]
        for t in range((f+1)//2): I.append('%d %d %d %s'%(i,len(p),t,' '.join(map(str,p[1:]))))
    o=subprocess.run(['timeout','50','out/one',lim,'1'],input='\n'.join(I),capture_output=True,text=True).stdout
    for x in o.split('\n'):
        if x: i,t,a=map(int,x.split()[:3]);f=R[i][1];R[i][2][t]=R[i][2][f-1-t]={1:'1',0:'0',-1:'?'}[a]
    return [(m,f,''.join(s)) for m,f,s in R.values()]
if __name__=='__main__':
    for pat in ['((())(())L)','(((())L)())','(((())(())L))','((((()))L)())','((()())(()L))','(((()))(())L)','(((())(()))L)','((())(())(())L)','((())(()())(L))','(((())(()))(L))']:
        ms=[pat.replace('L','()'*L) for L in (1,2,3,4,5,6,8,10)]
        print(pat);
        for (m,f,s),L in zip(sets(ms),(1,2,3,4,5,6,8,10)): print('   L=%-2d slots %-14s balance %s'%(L,s,format(balance(par(m)),'0%db'%f)[::-1] if f<14 else '-'))
