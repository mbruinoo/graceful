// One forced example of the 64-sum mask, for wide.h as it is and for the patched copy (compiled twice, see run.sh).
// Words 1^k and 1^k 0 (one leaf on every spine node; the last one bare): the zigzag gives an alpha-labelling at every size, first spine node on place 0.
// For each size: does the search find a labelling with node 0 on place 0; what does valid() say about the zigzag, which is right; and about two wrong fillings.
#include "wide.h"
#include <set>
static bool right(const Tree&t,const int*p){ // from the definition, with sets
  std::set<int> s;std::set<std::pair<int,int>> q;for(int x=0;x<t.n;x++){if(p[x]<0||p[x]>=t.sz[t.side[x]])return false;q.insert({t.side[x],p[x]});for(int i=0;i<t.deg[x];i++)s.insert(p[x]+p[t.nb[x][i]]);}
  return (int)q.size()==t.n&&(int)s.size()==t.n-1&&*s.begin()==0&&*s.rbegin()==t.n-2;}
int main(){for(int n=62;n<=66;n++){Tree t(str(n/2,'1')+(n%2?"0":""));Search S;int r=S.run(t,0,0,-1,-1,3000,3000);
    bool ok=r==1&&right(t,S.pl);Search Z;Z.T=&t;int k[2]={0,0};for(int i=0;i<t.L;i++){Z.pl[i]=k[i&1]++;if(t.lf[i]>=0)Z.pl[t.lf[i]]=k[!(i&1)]++;}
    bool zr=right(t,Z.pl),zv=Z.valid();std::swap(Z.pl[1],Z.pl[t.lf[0]]);std::swap(Z.pl[2],Z.pl[t.lf[1]]);bool wr=right(t,Z.pl),wv=Z.valid();for(int x=0;x<t.n;x++)Z.pl[x]=0;bool w0=Z.valid();
    printf("n=%d sums %d: search %s%s | zigzag right %d, valid() %d | two swaps right %d, valid() %d | all on place 0, valid() %d\n",n,n-1,r==1?"found":r==0?"IMPOSSIBLE":"gave up",r==1?(ok?", right":", WRONG"):"",zr,zv,wr,wv,w0);}}
