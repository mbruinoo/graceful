// tab.cpp n [J] : referee r_A, own code from the definitions.
// Goes through every graceful labelling (labels 0..n-1, differences 1..n-1) of every tree on n nodes, v = the node on label 0.
// For every leaf y not equal v: delete y, close the gap, test "still graceful" by recomputing all differences.
// Table: (rooted tree T, leaf y up to symmetry) -> number of labellings in which y comes off alone.  T - y = T', parent of y = p : this is I(T',v,p).
// The list of (T,y) comes from a separate generator of rooted trees, so zeros are listed too.  Output: degv  I  parent-is-v  p-is-leaf-of-T'  code (y = [])
// with J: pairs (y,a) of leaves on different parents, both not v, y's parent of degree >= 3 : number of labellings in which each comes off alone.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; typedef unsigned __int128 UU;
static inline U mix(U x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;return x^(x>>33);}
int n,N;bool J; const U C0=0x1234567,CY=0x9999991,CA=0x777777123ULL;
static inline U up(U sum){return mix(sum+0x9e3779b97f4a7c15ULL);} static inline U ch(U h){return mix(h*5+3);}
struct Wk{ int comp[20],lo[20],par[20],ord[20],deg[20],adj[20][20]; U sum[20],h[20]; unordered_map<U,U> M,JM; U lines=0;
 void leaf(){ lines++; memset(deg,0,sizeof deg); for(int l=1;l<=N;l++){int a=lo[l],b=a+l;adj[a][deg[a]++]=b;adj[b][deg[b]++]=a;}
  int c=0;ord[c++]=0;par[0]=-1;for(int i=0;i<c;i++){int u=ord[i];for(int j=0;j<deg[u];j++){int w=adj[u][j];if(w!=par[u]){par[w]=u;ord[c++]=w;}}}
  int off[20],k=0; for(int y=1;y<n;y++)if(deg[y]==1){ unsigned s=0;bool ok=true; for(int l=1;l<=N;l++){int a=lo[l],b=a+l; if(a==y||b==y)continue; int a2=a-(a>y),b2=b-(b>y); s|=1u<<(b2-a2);} ok=(s==((1u<<N)-2)); if(ok)off[k++]=y; }
  if(!k)return; for(int i=0;i<n;i++)sum[i]=C0; for(int i=n-1;i>=0;i--){int u=ord[i];h[u]=up(sum[u]);if(i)sum[par[u]]+=ch(h[u]);}
  auto mark=[&](int y,int a){ // recompute along the two paths
    U s2[20]; bool d[20]={0}; memcpy(s2,sum,sizeof(U)*n); U h2[20]; memcpy(h2,h,sizeof(U)*n); s2[y]=CY; d[y]=1; if(a>=0){s2[a]=CA;d[a]=1;}
    for(int i=n-1;i>=0;i--){int u=ord[i]; if(!d[u])continue; h2[u]=up(s2[u]); if(i){int q=par[u]; s2[q]+=ch(h2[u])-ch(h[u]); d[q]=1;}} return h2[0]; };
  auto mark1=[&](int y){U nh=up(CY);int u=y;while(par[u]>=0){int q=par[u];U s=sum[q]-ch(h[u])+ch(nh);nh=up(s);u=q;}return nh;};
  if(!J)for(int i=0;i<k;i++)M[mark1(off[i])]++;
  else for(int i=0;i<k;i++)for(int j=0;j<k;j++){int y=off[i],a=off[j];if(par[y]==par[a]||!par[y]||!par[a]||deg[par[y]]<3||deg[0]<3)continue;JM[mark(y,a)]++;}}
 void rec(int l){ if(!l){leaf();return;} for(int i=0;i+l<=N;i++){int A=comp[i],B=comp[i+l];if(A==B)continue;int sv[20];memcpy(sv,comp,sizeof(int)*n);for(int q=0;q<n;q++)if(comp[q]==B)comp[q]=A;lo[l]=i;rec(l-1);memcpy(comp,sv,sizeof(int)*n);}}
 void pre(int l,int stop,vector<vector<int>>&out,vector<int>&c){ if(l==stop){out.push_back(c);return;} for(int i=0;i+l<=N;i++){int A=comp[i],B=comp[i+l];if(A==B)continue;int sv[20];memcpy(sv,comp,sizeof sv);for(int q=0;q<n;q++)if(comp[q]==B)comp[q]=A;c.push_back(i);pre(l-1,stop,out,c);c.pop_back();memcpy(comp,sv,sizeof sv);}}
};
// rooted trees by canonical codes, built from forests (own generator)
vector<vector<string>> RT; // RT[m] codes
void gen(int m){ // all multisets of trees with total m-1
  vector<string>&o=RT[m]; vector<pair<int,int>> pool; for(int s=1;s<m;s++)for(int i=0;i<(int)RT[s].size();i++)pool.push_back({s,i});
  vector<string> cur; function<void(int,int)> r=[&](int rest,int from){ if(!rest){auto c=cur;sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;o.push_back(s+")");return;} for(int i=from;i<(int)pool.size();i++){if(pool[i].first>rest)break;cur.push_back(RT[pool[i].first][pool[i].second]);r(rest-pool[i].first,i);cur.pop_back();}}; r(m-1,0);}
int main(int c,char**v){ n=atoi(v[1]);N=n-1;J=c>2; Wk base; for(int i=0;i<20;i++)base.comp[i]=i; vector<vector<int>> P;vector<int>cc; int st=max(0,N-5); base.pre(N,st,P,cc);
 int T=omp_get_max_threads(); vector<Wk> w(T);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<P.size();z++){Wk&x=w[omp_get_thread_num()];for(int i=0;i<20;i++)x.comp[i]=i;for(size_t q=0;q<P[z].size();q++){int l=N-q,i=P[z][q],A=x.comp[i],B=x.comp[i+l];for(int e=0;e<n;e++)if(x.comp[e]==B)x.comp[e]=A;x.lo[l]=i;}x.rec(st);}
 unordered_map<U,U> M; U L=0;for(auto&x:w){L+=x.lines;for(auto&e:(J?x.JM:x.M))M[e.first]+=e.second;}
 RT.resize(n+1);for(int m=1;m<=n;m++)gen(m); fprintf(stderr,"n %d lines %llu rooted trees %zu keys %zu\n",n,L,RT[n].size(),M.size());
 size_t hit=0,rows=0;
 for(auto&t:RT[n]){ int d[20],par[20],k=0;vector<int>s;vector<vector<int>>kid(n);for(char q:t){if(q=='('){par[k]=s.empty()?-1:s.back();if(!s.empty())kid[s.back()].push_back(k);s.push_back(k++);}else s.pop_back();}
  if(J&&kid[0].size()<3)continue;
  auto code=[&](int y,int a,U&hh){function<pair<string,U>(int)> f=[&](int u)->pair<string,U>{U sm=u==y?CY:u==a?CA:C0;vector<string>q;for(int x:kid[u]){auto e=f(x);q.push_back(e.first);sm+=ch(e.second);}sort(q.begin(),q.end());string r=u==y?"[":u==a?"{":"(";for(auto&x:q)r+=x;r+=u==y?"]":u==a?"}":")";return {r,up(sm)};};auto e=f(0);hh=e.second;return e.first;};
  set<string> done; for(int y=1;y<n;y++)if(kid[y].empty()){ if(!J){U h;string s1=code(y,-1,h);if(!done.insert(s1).second)continue;auto it=M.find(h);U I=it==M.end()?0:it->second;hit+=I>0;rows++;printf("%zu %llu %d %d %s\n",kid[0].size(),I,par[y]==0,kid[par[y]].size()==1,s1.c_str());}
   else for(int a=1;a<n;a++)if(a!=y&&kid[a].empty()&&par[a]!=par[y]&&par[a]&&par[y]&&kid[par[y]].size()>=2){U h;string s1=code(y,a,h);if(!done.insert(s1).second)continue;auto it=M.find(h);U I=it==M.end()?0:it->second;hit+=I>0;rows++;printf("%llu %s\n",I,s1.c_str());}}}
 fprintf(stderr,"rows %zu nonzero %zu (must equal keys: %s)\n",rows,hit,hit==M.size()?"yes":"NO"); }
