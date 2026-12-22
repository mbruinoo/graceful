// One rooted tree at a time (up to 31 nodes, if it has few enough lines): all lines with v on slot 0, then the spanning tree of the step distance, for var 0, 1, 2 (see lib.h) and
// var 3: the brackets at ONE node of each line (all of them, not only to leaves) and all leaf brackets are free.
// usage: tree 'code' ...    CAP: stop at this many lines (default 60000). NB=1: neighbours per line for J = 2..5, var 2. HUB=1: slots taken by the largest hub off v.
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std; typedef unsigned char u8; struct alignas(32) L{u8 i[32];};typedef vector<vector<int>> Adj;typedef unsigned M;
string code(const Adj&a,int u,int par){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
int N,D;string tg;vector<int>td;vector<L>A;size_t CAP=60000;bool capd;
void adj(const L&x,Adj&a){a.assign(N+1,{});for(int l=1;l<=N;l++){int i=x.i[l-1];a[i].push_back(i+l);a[i+l].push_back(i);}}
struct S{int dg[32],p[32];L cur;};
bool dom(const S&s){int c[32]={0};for(int i=1;i<=N;i++)c[s.dg[i]]++;int t=0;for(int d=31;d>0;d--){t+=c[d];if(t>td[d])return 0;}return 1;}
void rec(int l,S&s){if(capd)return;if(!l){Adj a;adj(s.cur,a);if(code(a,0,-1)==tg){
   #pragma omp critical
   {A.push_back(s.cur);if(A.size()>=CAP)capd=1;}}return;}
 for(int i=0;i+l<=N;i++){int j=i+l;if(s.p[i]==s.p[j]||(!i&&s.dg[0]>=D))continue;S t=s;for(int q=0;q<=N;q++)if(t.p[q]==s.p[i])t.p[q]=s.p[j];t.dg[i]++;t.dg[j]++;if(!dom(t))continue;t.cur.i[l-1]=i;rec(l-1,t);}}
inline M eq(const L&a,const L&b){return _mm256_movemask_epi8(_mm256_cmpeq_epi8(_mm256_load_si256((const __m256i*)&a),_mm256_load_si256((const __m256i*)&b)))&((1u<<N)-1);}
vector<M> ms(const L&x,int var){if(!var)return{0};Adj a;adj(x,a);M v0=0,all=0;vector<M>h(N+1,0),st(N+1,0);for(int q=0;q<=N;q++)for(int w:a[q]){M b=1u<<(abs(w-q)-1);st[q]|=b;if(w&&a[w].size()==1){h[q]|=b;all|=b;if(!q)v0|=b;}}if(var==2)return{all};vector<M>r;if(var==3){for(int q=1;q<=N;q++)r.push_back(st[q]|all);return r;}r={v0};for(int q=1;q<=N;q++)if(h[q])r.push_back(h[q]|v0);return r;}
int main(int c,char**v){if(getenv("CAP"))CAP=atol(getenv("CAP"));for(int g=1;g<c;g++){string s=v[g];int n=count(s.begin(),s.end(),'(');N=n-1;Adj a(n);vector<int>st;int t=0;for(char ch:s)if(ch=='('){if(st.size()){a[st.back()].push_back(t);a[t].push_back(st.back());}st.push_back(t++);}else st.pop_back();tg=code(a,0,-1);D=a[0].size();td.assign(33,0);for(int d=31;d>0;d--){td[d]=td[d+1];for(int i=1;i<n;i++)td[d]+=(int)a[i].size()==d;}
  A.clear();capd=0;S z;memset(&z,0,sizeof z);memset(&z.cur,255,sizeof(L));for(int i=0;i<n;i++)z.p[i]=i;vector<S>pre{z};int l=N;for(;l>max(1,N-5);l--){vector<S>nx;for(auto&s:pre)for(int i=0;i+l<=N;i++){int j=i+l;if(s.p[i]==s.p[j]||(!i&&s.dg[0]>=D))continue;S t=s;for(int q=0;q<=N;q++)if(t.p[q]==s.p[i])t.p[q]=s.p[j];t.dg[i]++;t.dg[j]++;if(!dom(t))continue;t.cur.i[l-1]=i;nx.push_back(t);}pre=nx;}
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<pre.size();i++)rec(l,pre[i]);
  int m=A.size();printf("%s n=%d lines %d%s",tg.c_str(),n,m,capd?" (capped, no answer)":"");if(capd||m<2){puts("");continue;}
  if(getenv("HUB")){map<int,int>H;Adj b;int k=0;for(int i=1;i<n;i++)k=max(k,(int)a[i].size());for(auto&x:A){adj(x,b);for(int i=1;i<n;i++)if((int)b[i].size()==k)H[i]++;}printf("  hub (degree %d) on slot:",k);for(auto&e:H)printf(" %d:%d",e.first,e.second);}
  for(int var=0;var<4;var++){vector<vector<M>>Q(m);for(int i=0;i<m;i++)Q[i]=ms(A[i],var);vector<int>best(m,99),un(m-1),J;iota(un.begin(),un.end(),1);int x=0;vector<array<int,1>>E;auto dist=[&](int x,int y){M e=eq(A[x],A[y]);int d=99;for(M p:Q[x])for(M r:Q[y])d=min(d,N-__builtin_popcount(e|(p&r)));return d;};
   vector<int>ord;while(!un.empty()){int k=un.size();
     #pragma omp parallel for schedule(static) if(k>3000)
     for(int i=0;i<k;i++){int y=un[i];if(best[y]>1)best[y]=min(best[y],dist(x,y));}int bi=0;for(int i=0;i<k;i++)if(best[un[i]]<best[un[bi]])bi=i;x=un[bi];J.push_back(best[x]);un[bi]=un.back();un.pop_back();}
   // largest component for a threshold: Prim order cut at larger entries
   int mx=*max_element(J.begin(),J.end());printf("\n   var %d: joined from J=%d;",var,mx);for(int j=2;j<mx;j++){int bs=1,cu=1;for(int d:J){if(d<=j)cu++;else cu=1;bs=max(bs,cu);}printf(" J=%d outside %d",j,m-bs);}
   if(getenv("NB")&&var==2){long s[7]={0},z0[7]={0};int W=min(m,400);
     #pragma omp parallel for reduction(+:s,z0)
     for(int q=0;q<W;q++){int x=(long)q*m/W;int c[7]={0};for(int y=0;y<m;y++)if(y!=x){int d=dist(x,y);if(d<7)c[d]++;}for(int j=1;j<7;j++){c[j]+=c[j-1];s[j]+=c[j];z0[j]+=!c[j];}}
     printf("  | mean neighbours");for(int j=1;j<6;j++)printf(" J=%d %.1f (none %.3f)",j,(double)s[j]/W,(double)z0[j]/W);}}
  puts("");fflush(stdout);}}
