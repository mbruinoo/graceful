// The zigzag with one leaf on v (legs k, 1): how far is every other line, and at which lengths do they differ?  Z: 0-N, 0-(N-1), 1-(N-1), 1-(N-2), ...
// prints: fewest brackets that differ; the largest ratio of neighbouring lengths in the set of differing lengths (0 put in as length 1); least "smallest differing length". usage: zig kmax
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

int main(int c,char**v){CAP=3000000;for(int k=3;k<=atoi(v[1]);k++){string s="(()"+string(k,'(')+string(k,')')+")";lines(s);int m=A.size();L z;memset(&z,255,sizeof z);z.i[N-1]=0;for(int l=N-1;l;l--)z.i[l-1]=(N-1-l+1)/2;
  int z0=-1;for(int x=0;x<m;x++)if(eq(A[x],z)==((1u<<N)-1))z0=x;int best=99,bx=0,big=0;double br=0;int rx=0;for(int x=0;x<m;x++)if(x!=z0){vector<int>R;M e=eq(A[x],z);for(int l=1;l<=N;l++)if(!(e>>(l-1)&1))R.push_back(l);if((int)R.size()<best)best=R.size(),bx=x;double q=R[0];for(size_t i=1;i<R.size();i++)q=max(q,(double)R[i]/R[i-1]);if(q>br)br=q,rx=x;big=max(big,R[0]);}
  {int g=0,gx=0;map<int,int>fr;for(int x=0;x<m;x++)if(x!=z0){M e=eq(A[x],z);int hi=N;while(e>>(hi-1)&1)hi--;fr[N-hi]++;int run=0;for(int l=hi;2*l>N+2;l--){if(e>>(l-1)&1){if(++run>g)g=run,gx=x;}else run=0;}}printf("  longest untouched run of lengths above N/2, below the first change: %d;  first change at N-",g);for(auto&q:fr)printf(" %d:%d",q.first,q.second);printf("\n   ");for(int l=N;l;l--)printf(" %s%d-%d",eq(A[gx],z)>>(l-1)&1?"":"*",A[gx].i[l-1],A[gx].i[l-1]+l);puts("");}
  printf("k=%d n=%d lines %d zigzag there: %d; nearest line differs in %d brackets; largest ratio %.2f; largest smallest-length %d\n",k,N+1,m,z0>=0,best,br,big);for(int x:{bx,rx}){printf("    differing lengths:");M e=eq(A[x],z);for(int l=N;l;l--)if(!(e>>(l-1)&1))printf("  %d: %d-%d",l,A[x].i[l-1],A[x].i[l-1]+l);puts("");}fflush(stdout);}}
