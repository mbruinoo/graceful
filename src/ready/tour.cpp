// Run 6: which steps "take D off, move nothing else" reach each row. usage: tour nmin nmax
#include "lines.h"
enum{LEAF=1,TWIN=2,P1=4,P2=8,LEG2=16,LEG3=32,BR=64,TRI=128,WEAK=256};
static const char*NMS[]={"leaf","twin","two leaves of one node","two leaves of two nodes","leg of 2","leg of 3","branch of 2 or more","three leaves"};
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);struct I{string name;long cnt;int f;};for(int n=a;n<=b;n++){int N=n-1,T=omp_get_max_threads();vector<unordered_map<u64,I>> P(T);
 #pragma omp parallel for schedule(static,1)
 for(int id=0;id<T;id++){Tree t;Enum e;e.N=N;e.mindeg=3;auto&Q=P[id];e.f=[&](const Line&L){unsigned m=readyMask(L.a,N);if(!m)return;build(L,N,t);int d0=t.adj[0].size();
   bool have=false;vector<pair<int,unsigned>> rem;/*type, ready mask in old slots*/vector<int> v0;
   auto test=[&](unsigned D,int type){int k=__builtin_popcount(D);int sh[17];for(int i=0,s=0;i<=N;i++){sh[i]=i-s;if(D>>i&1)s++;}Line S;memset(&S,0,16);unsigned seen=0;for(int l=1;l<=N;l++){int x=L.a[l],y=x+l;if((D>>x&1)||(D>>y&1))continue;int d=sh[y]-sh[x];if(seen>>d&1)return;seen|=1u<<d;S.a[d]=sh[x];}
     unsigned r=readyMask(S.a,N-k),o=0;for(int i=1;i<=N;i++)if(!(D>>i&1)&&(r>>sh[i]&1)){int dg=0;for(int q:t.adj[i])dg+=!(D>>q&1);if(dg>=2)o|=1u<<i;}int dv=0;for(int q:t.adj[0])dv+=!(D>>q&1);if(dv<3||!o)return;rem.push_back({type,o});};
   auto go=[&]{have=true;vector<int> lf;for(int z=1;z<=N;z++)if(t.adj[z].size()==1)lf.push_back(z);
     for(size_t i=0;i<lf.size();i++){int z=lf[i],q=t.adj[z][0];bool tw=false;for(int s:lf)tw|=s!=z&&t.adj[s][0]==q;test(1u<<z,LEAF|(tw?TWIN:0));
       for(size_t j=i+1;j<lf.size();j++){test(1u<<z|1u<<lf[j],t.adj[lf[j]][0]==q?P1:P2);for(size_t k=j+1;k<lf.size();k++)test(1u<<z|1u<<lf[j]|1u<<lf[k],TRI);}}
     // branches
     function<unsigned(int,int)> rec=[&](int x,int par){unsigned D=1u<<x;for(int y:t.adj[x])if(y!=par)D|=rec(y,x);if(par>=0&&D!=(1u<<x)){int k=__builtin_popcount(D);bool bare=true;for(int i=1;i<=N;i++)if(D>>i&1&&t.adj[i].size()>2)bare=false;test(D,BR|(bare&&k==2?LEG2:0)|(bare&&k==3?LEG3:0));}return D;};rec(0,-1);};
   for(int p=1;p<=N;p++)if(m>>p&1){if(t.adj[p].size()<2)continue;u64 h=hsh(t,0,-1,p);auto&i=Q[h];if(!i.cnt++)i.name=nm(t,0,-1,p);if((i.f&255)==255||((i.f&LEAF)&&i.cnt>200000))continue;if(!have)go();for(auto&r:rem)if(r.second>>p&1)i.f|=r.first;}};e.run(0,id,T);}
 unordered_map<u64,I> A;for(auto&Q:P)for(auto&k:Q){auto&i=A[k.first];i.name=k.second.name;i.cnt+=k.second.cnt;i.f|=k.second.f;}
 long R=A.size();printf("n=%d rows %ld; rows NOT reached by:",n,R);auto miss=[&](int f){long q=0;for(auto&k:A)q+=!(k.second.f&f);return q;};for(int i=0;i<8;i++)printf(" %s %ld;",NMS[i],miss(1<<i));
 printf("\n   leaf+pair of one node %ld; leaf+pair of two nodes %ld; leaf+any pair %ld; leaf+branch %ld; leaf+pairs+branch %ld; all %ld\n",miss(LEAF|P1),miss(LEAF|P2),miss(LEAF|P1|P2),miss(LEAF|BR),miss(LEAF|P1|P2|BR),miss(255));
 for(int i=0;i<8;i++){vector<string> o;for(auto&k:A){int f=k.second.f&~TWIN;int want=1<<i;if(i==1)continue;int same=want==LEG2||want==LEG3?want|BR:want;if((f&want)&&!(f&~same))o.push_back(k.second.name+" ("+to_string(k.second.cnt)+")");}if(o.size()){sort(o.begin(),o.end());printf("   only %s: %zu, e.g. %s\n",NMS[i],o.size(),o[0].c_str());}}
 vector<string> o;for(auto&k:A)if(!(k.second.f&(LEAF|P1|P2)))o.push_back(k.second.name+" ("+to_string(k.second.cnt)+")"+((k.second.f&255)?"":" none at all"));sort(o.begin(),o.end());for(auto&s:o)printf("   neither leaf nor pair: %s\n",s.c_str());
 if(n==b||n==11){o.clear();for(auto&k:A)if(!(k.second.f&LEAF)){string s=k.second.name+" lines "+to_string(k.second.cnt)+":";for(int i=2;i<8;i++)if(k.second.f>>i&1)s+=string(" ")+NMS[i]+",";o.push_back(s);}sort(o.begin(),o.end());for(auto&s:o)printf("     noleaf %s\n",s.c_str());}fflush(stdout);}}
