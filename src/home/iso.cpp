// How lonely can a line be? For one rooted tree: distance (var) from every line to its nearest other line; prints the loneliest ones. usage: iso var 'code' ...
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

void lines(const string&s){int n=count(s.begin(),s.end(),'(');N=n-1;Adj a(n);vector<int>st;int t=0;for(char ch:s)if(ch=='('){if(st.size()){a[st.back()].push_back(t);a[t].push_back(st.back());}st.push_back(t++);}else st.pop_back();tg=code(a,0,-1);D=a[0].size();td.assign(33,0);for(int d=31;d>0;d--){td[d]=td[d+1];for(int i=1;i<n;i++)td[d]+=(int)a[i].size()==d;}
  A.clear();capd=0;S z;memset(&z,0,sizeof z);memset(&z.cur,255,sizeof(L));for(int i=0;i<n;i++)z.p[i]=i;vector<S>pre{z};int l=N;for(;l>max(1,N-5);l--){vector<S>nx;for(auto&s:pre)for(int i=0;i+l<=N;i++){int j=i+l;if(s.p[i]==s.p[j]||(!i&&s.dg[0]>=D))continue;S t=s;for(int q=0;q<=N;q++)if(t.p[q]==s.p[i])t.p[q]=s.p[j];t.dg[i]++;t.dg[j]++;if(!dom(t))continue;t.cur.i[l-1]=i;nx.push_back(t);}pre=nx;}
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<pre.size();i++)rec(l,pre[i]);}
bool TL(const L&x,int N){return !x.i[N-1]&&!x.i[N-2];}

int main(int c,char**v){CAP=400000;int var=atoi(v[1]);for(int g=2;g<c;g++){lines(v[g]);int m=A.size();if(capd){printf("%s capped\n",v[g]);continue;}vector<vector<M>>Q(m);for(int x=0;x<m;x++)Q[x]=ms(A[x],var);vector<int>b(m,99);
  #pragma omp parallel for schedule(dynamic,16)
  for(int x=0;x<m;x++){int bb=99;for(int y=0;y<m&&bb>2;y++)if(y!=x){M e=eq(A[x],A[y]);for(M p:Q[x])for(M r:Q[y])bb=min(bb,N-__builtin_popcount(e|(p&r)));}b[x]=bb;}
  map<int,int>H;for(int x:b)H[x]++;int k=H.rbegin()->first;printf("n=%d lines %d  nearest other line at distance (<=2 lumped)",N+1,m);for(auto&e:H)printf(" %d:%d",e.first,e.second);puts("");int sh=0;for(int x=0;x<m&&sh<2;x++)if(b[x]==k){sh++;printf("   ");for(int l=N;l;l--)printf(" %d-%d",A[x].i[l-1],A[x].i[l-1]+l);puts("");}fflush(stdout);}}
