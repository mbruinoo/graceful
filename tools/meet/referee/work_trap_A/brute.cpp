// brute.cpp: plain search, no lemma used. A line = array p, p[c] = slot of the next node towards v; v on slot 0. A step puts one leaf, or any two leaves not hanging on each other, on leaves or on v;
// it is allowed when the new lengths are 1..M-1, each once, and nothing else is asked.
//  brute leave LO HI [K=2] : per r, from the open lines with r nodes, first step to a line that is not open, then everything. Prints r, most nodes added, lines met. With DUMP=1 the lines themselves.
//  brute tower CAP legs... : everything reachable from the single edge, legs packed under the target. YES / NO. Knows nothing of open lines.
//  brute facts N K         : on ALL graceful lines of spiders (v in the centre, at most K legs) to N nodes: open lines per size, steps from not open to open, longest runs on one leg outside open lines.
#include <bits/stdc++.h>
using namespace std;typedef vector<short> P;static int K=2;
struct H{size_t operator()(const P&p)const{unsigned long long h=p.size();for(short x:p)h=(h^x)*0x9e3779b97f4a7c15ULL,h^=h>>29;return h;}};typedef unordered_set<P,H> Set;
static vector<int> deg(const P&p){vector<int>c(p.size());for(size_t i=1;i<p.size();i++)c[p[i]]++;return c;}
static vector<int> legs(const P&p){auto c=deg(p);vector<int>o;for(size_t t=1;t<p.size();t++)if(!c[t]){int k=0,x=t;while(x)x=p[x],k++;o.push_back(k);}sort(o.rbegin(),o.rend());return o;}
static bool isopen(const P&p){int m=p.size();int a=0,b=m,u=0,w=0;for(int c=1;c<m;c++){int l=min(c,(int)p[c]),h=max(c,(int)p[c]);a=max(a,l);b=min(b,h);if(h-l==1)u=c,w=p[c];}if(a>=b)return false;auto d=deg(p);return !d[u]||(w&&!d[w]);}
template<class Fn>static void ups(const P&p,Fn out,bool pairs=true){int m=p.size();auto ch=deg(p);vector<short>lo(m),hi(m);for(int c=1;c<m;c++){int d=abs(c-p[c]);lo[d]=min(c,(int)p[c]);hi[d]=max(c,(int)p[c]);}
  static vector<unsigned>us;static unsigned st=0;if(us.size()<(size_t)m+4)us.assign(m+300,0);auto may=[&](int x){return x?ch[x]==0:ch[0]<K;};
  for(int j=1;j<=(pairs?2:1);j++)for(int g=1;g<=m;g++)for(int h=(j==1?m+9:g);h<=(j==1?m+9:m);h++){st++;bool ok=true;for(int d=1;d<m;d++){int e=d+(lo[d]<g&&g<=hi[d])+(lo[d]<h&&h<=hi[d]);if(us[e]==st){ok=false;break;}us[e]=st;}if(!ok)continue;
    int f[2],k=0;for(int d=1;d<m+j;d++)if(us[d]!=st)f[k++]=d;auto nw=[&](int x){return x+(g<=x)+(h<=x);};vector<int>inv(m+j,-1);for(int x=0;x<m;x++)inv[nw(x)]=x;int n[2]={g,h+1};
    for(int t=0;t<j;t++)for(int s=0;s<(1<<j);s++){int q[2];bool good=true;for(int i=0;i<j;i++){q[i]=n[i]+(s>>i&1?1:-1)*f[i^t];if(q[i]<0||q[i]>=m+j||inv[q[i]]<0||!may(inv[q[i]]))good=false;}if(!good)continue;if(j==2&&q[0]==q[1]&&(q[0]||ch[0]+2>K))continue;
      P z(m+j,-1);for(int c=1;c<m;c++)z[nw(c)]=nw(p[c]);for(int i=0;i<j;i++)z[n[i]]=q[i];out(z,j);}}}
static P open_(int R,int sp){P p(R+sp,0);p[0]=-1;int a=0,l=0,h=R-1;for(int k=1;k<R;k++){int b=k%2?h--:++l;p[b]=a;a=b;}return p;}
int main(int c,char**v){string mo=v[1];
  if(mo=="leave"){if(c>4)K=atoi(v[4]);for(int r=atoi(v[2]);r<=atoi(v[3]);r++){map<int,Set>L;for(int s=0;s<K;s++)L[r].insert(open_(r-s,s));int best=0;long n=0;for(int m=r;L.count(m)||L.count(m+1);m++){for(auto&p:L[m]){if(m>r){n++;best=max(best,m-r);if(getenv("DUMP")){printf("L %d",r);for(short x:p)printf(" %d",x);puts("");}}ups(p,[&](const P&z,int){if(m==r&&isopen(z))return;L[z.size()].insert(z);});}L.erase(m);}
      printf("%d %d %ld\n",r,best,n);fflush(stdout);}}
  if(mo=="tower"){long cap=atol(v[2]);vector<int>t;for(int i=3;i<c;i++)t.push_back(atoi(v[i]));sort(t.rbegin(),t.rend());K=t.size();int N=1;for(int x:t)N+=x;vector<Set>L(N+3);L[2].insert(P{-1,0});long met=0,goal=0,big=0;
    for(int m=2;m<=N&&met<=cap;m++){met+=L[m].size();big=max(big,(long)L[m].size());for(auto&p:L[m]){if(m==N){goal++;continue;}ups(p,[&](const P&z,int){if((int)z.size()>N)return;auto g=legs(z);for(size_t i=0;i<g.size();i++)if(g[i]>t[i])return;L[z.size()].insert(z);});}L[m]=Set();}
    for(int x:t)printf("%d ",x);printf(": %s, goal lines %ld, lines met %ld, most at one size %ld\n",met>cap?"OPEN":goal?"YES":"NO",goal,met,big);}
  if(mo=="facts"){int N=atoi(v[2]);K=atoi(v[3]);for(int n=3;n<=N;n++){Set S;// all graceful lines, longest bracket first, union-find
      vector<pair<int,int>>e;vector<int>dg(n);function<void(int,vector<int>)>rec=[&](int d,vector<int>f){if(!d){vector<vector<int>>g(n);for(auto&x:e)g[x.first].push_back(x.second),g[x.second].push_back(x.first);P p(n,-1);vector<int>q{0};for(size_t i=0;i<q.size();i++)for(int y:g[q[i]])if(y!=p[q[i]])p[y]=q[i],q.push_back(y);S.insert(p);return;}
        for(int a=0;a+d<n;a++){int b=a+d;if(f[a]==f[b]||dg[a]>=(a?2:K)||dg[b]>=2)continue;auto h=f;for(int&x:h)if(x==f[b])x=f[a];e.push_back({a,b});dg[a]++;dg[b]++;rec(d-1,h);e.pop_back();dg[a]--;dg[b]--;}};vector<int>f(n);iota(f.begin(),f.end(),0);rec(n-1,f);
      long op=0,bad=0,z=0,st=0;map<int,long>run,runl,run0;for(auto&p:S){bool o=isopen(p);if(o){op++;for(int s=0;s<K&&s<n-1;s++)z+=p==open_(n-s,s);continue;}ups(p,[&](const P&q,int){st++;bad+=isopen(q);});
        auto d=deg(p);for(int t=0;t<n;t++){if(t?d[t]>0:d[0]>=K)continue;// longest run of single leaves on this tip
          function<int(const P&,int)>dep=[&](const P&q,int tip){int best=0;if((int)q.size()>n+7)return 0;ups(q,[&](const P&w,int){// find the new node: a leaf whose removal gives q
              auto dw=deg(w);for(int x=1;x<(int)w.size();x++)if(!dw[x]){P u;for(int y=0;y<(int)w.size();y++)if(y!=x)u.push_back(w[y]<0?-1:w[y]-(w[y]>x));if(u==q){int par=w[x]-(w[x]>x);if(par==tip)best=max(best,1+dep(w,x));}}},false);return best;};
          int r=dep(p,t);(t==0?run0:t==n-1?runl:run)[r]++;}}
      printf("n=%d K=%d: graceful lines %zu, open %ld (zigzags %ld); steps from not open %ld, into open %ld; runs on a leg: tip inside",n,K,S.size(),op,z,st,bad);for(auto&x:run)printf(" %d:%ld",x.first,x.second);printf(" | tip last");for(auto&x:runl)printf(" %d:%ld",x.first,x.second);printf(" | new leg");for(auto&x:run0)printf(" %d:%ld",x.first,x.second);puts("");fflush(stdout);}}}
