// complete search for single pieces that `lab` did not find.  usage: piece WORD SIDE P Q ...   prints the graceful numbers, tested from the definition by the caller's eye: all places, sums 0..n-2
#include "small.h"
int main(int c,char**v){for(int a=1;a+3<c;a+=4){string w=v[a];int s=atoi(v[a+1]),P=atoi(v[a+2]),Q=atoi(v[a+3]),z[2];sides(w,s,z);int e=(s+w.size()+1)&1,n=cntn(w);string r(w.rbegin(),w.rend());bool done=false;
  for(long L=2000000;L<4000000000L&&!done;L*=6)for(int m=0;m<4&&!done;m++){bool rv=m&1,tn=m&2;int p=tn?z[s]-1-P:P,q=tn?z[e]-1-Q:Q;Ex x;int k=rv?x.run(r,e,q,p,L):x.run(w,s,p,q,L);if(k==0){printf("%s (%d,%d): impossible\n",v[a],P,Q);done=true;}
    if(k==1){set<int>g;set<pair<int,int>>pl;for(int i=0;i<n;i++){pl.insert({x.t.side[i],x.pl[i]});if(i)g.insert(x.pl[i]+x.pl[x.t.par[i]]);}bool ok=(int)pl.size()==n&&(int)g.size()==n-1&&*g.rbegin()==n-2&&x.pl[0]==(rv?q:p)&&x.pl[x.t.sp.back()]==(rv?p:q);printf("%s side %d (%d,%d): found, test %s%s%s\n",v[a],s,P,Q,ok?"right":"WRONG",rv?", backwards":"",tn?", turned":"");done=true;}}
  if(!done)printf("%s (%d,%d): gave up\n",v[a],P,Q);}}
