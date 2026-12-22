// all graceful lines with v on slot 0, every v; one row per (T',v,p-orbit).  ./rows n  -> code n deg(v) largest? L | p-code depth deg branch leaves orbit R I
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U;
static inline U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
struct Cls{U ex=~0ULL;U L=0,S=0;vector<array<U,4>>o;/*key,R,I,slotsum*/};
typedef unordered_map<U,Cls> Map;
int n,N;
struct W{int p[17];U k=0;Map M;int par[17],ord[17];U h[17],ok[17];
 int f(int x){while(p[x]!=x)x=p[x];return x;}
 void leaf(){int a[16][16],d[16]={0};unsigned over=0;int lo[17],hi[17];for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;lo[l]=i;hi[l]=i+l;}
  int c=0;ord[c++]=0;par[0]=-1;for(int i=0;i<c;i++){int u=ord[i];for(int j=0;j<d[u];j++){int w=a[u][j];if(w!=par[u]){par[w]=u;ord[c++]=w;}}}
  for(int i=0;i<n;i++)h[i]=0x1234567;for(int i=c-1;i>=0;i--){int u=ord[i];h[u]=mix(h[u]+0x9e3779b97f4a7c15ULL);if(i)h[par[u]]+=mix(h[u]*3+1);}
  ok[0]=mix(h[0]);for(int i=1;i<c;i++){int u=ord[i];ok[u]=mix(ok[par[u]]*5+h[u]);}
  int cnt[16]={0};int sg=0;for(int g=1;g<=N;g++){int kk=0;while(kk<N&&lo[N-kk]<g&&hi[N-kk]>=g)kk++;bool s=true;for(int l=N-kk-1;l>=1&&s;l--)if(lo[l]<g&&hi[l]>=g)s=false;if(!s)continue;sg++;int x=g-(N-kk+1);if(x>=0)cnt[x]++;x=g+N-kk;if(x<=N)cnt[x]++;}
  cnt[0]++; Cls&C=M[h[0]];C.L++;C.S+=sg;C.ex=min(C.ex,k);if(C.o.empty()){for(int i=0;i<n;i++){bool z=false;for(auto&t:C.o)z|=t[0]==ok[i];if(!z)C.o.push_back({ok[i],0,0,0});}}
  for(auto&t:C.o){int q=0;for(int i=0;i<n;i++)if(ok[i]==t[0])q+=cnt[i];t[2]+=q;t[1]+=q>0;}
 }
 void rec(int l){if(!l){leaf();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;k|=(U)i<<(4*(l-1));rec(l-1);k&=~(15ULL<<(4*(l-1)));p[x]=x;}}
};
string code(vector<vector<int>>&a,int u,int par,int m){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,m));sort(c.begin(),c.end());string s=u==m?"[":"(";for(auto&x:c)s+=x;return s+(u==m?"]":")");}
int main(int c,char**v){n=atoi(v[1]);N=n-1;vector<vector<int>>pre;int D=min(4,N);{vector<int>q(D);function<void(int)>r=[&](int i){if(i==D){pre.push_back(q);return;}for(int s=0;s+N-i<=N;s++){q[i]=s;r(i+1);}};r(0);}
 int T=omp_get_max_threads();vector<W>w(T);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<pre.size();z++){W&x=w[omp_get_thread_num()];for(int i=0;i<n;i++)x.p[i]=i;x.k=0;bool ok=true;for(int i=0;i<D&&ok;i++){int l=N-i,s=pre[z][i];int a=x.f(s),b=x.f(s+l);if(a==b)ok=false;x.p[a]=b;x.k|=(U)s<<(4*(l-1));}if(ok)x.rec(N-D);}
 Map&M=w[0].M;for(int t=1;t<T;t++)for(auto&e:w[t].M){Cls&C=M[e.first];if(C.o.empty()){C=e.second;continue;}C.L+=e.second.L;C.S+=e.second.S;C.ex=min(C.ex,e.second.ex);for(auto&a:C.o)for(auto&b:e.second.o)if(a[0]==b[0])a[1]+=b[1],a[2]+=b[2];}
 vector<Cls*>V;for(auto&e:M)V.push_back(&e.second);sort(V.begin(),V.end(),[](Cls*a,Cls*b){return a->ex<b->ex;});
 for(auto C:V){W x;x.k=C->ex;vector<vector<int>>a(n);int l0[17];for(int l=1;l<=N;l++){int i=(C->ex>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}
  x.leaf();size_t md=0;for(auto&b:a)md=max(md,b.size());string s=code(a,0,-1,-1);
  for(auto&t:C->o){int p=-1,orb=0;for(int i=0;i<n;i++)if(x.ok[i]==t[0]){if(p<0)p=i;orb++;}int dep=0;for(int q=p;x.par[q]>=0;q=x.par[q])dep++;function<int(int)>sz=[&](int u){int r=1;for(int w:a[u])if(w!=x.par[u])r+=sz(w);return r;};int lv=0;for(int w:a[p])if(w!=x.par[p]&&a[w].size()==1)lv++;
   printf("%s %d %d %d %llu %llu %s %d %d %d %d %d %llu %llu\n",s.c_str(),n,(int)a[0].size(),a[0].size()==md,C->L,C->S,code(a,0,-1,p).c_str(),dep,(int)a[p].size(),sz(p),lv,orb,t[1],t[2]);}}
}
