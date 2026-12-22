// Strong form for one tree T: for each leaf y not on v, every line of T-y with property R: how many steps (var, J) to a line ready for y whose insert has R again?
// R = any line (first row) and TL = the two longest brackets hang on v (second row). Exact. usage: strong var J 'code' ...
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
int main(int c,char**v){if(getenv("CAP"))CAP=atol(getenv("CAP"));else CAP=300000;int var=atoi(v[1]),J=atoi(v[2]);for(int g=3;g<c;g++){string T=v[g];int n=count(T.begin(),T.end(),'(');Adj a(n);vector<int>st;int t=0;for(char ch:T)if(ch=='('){if(st.size()){a[st.back()].push_back(t);a[t].push_back(st.back());}st.push_back(t++);}else st.pop_back();string Tc=code(a,0,-1);
  printf("%s n=%d\n",Tc.c_str(),n);set<string>seen;for(int y=1;y<n;y++)if(a[y].size()==1&&a[y][0]!=0){Adj b=a;int p=a[y][0];b[p].erase(find(b[p].begin(),b[p].end(),y));string s=code(b,0,-1);if(!seen.insert(s).second)continue;lines(s);int m=A.size();if(capd){printf("  minus leaf: %s capped\n",s.c_str());continue;}
    vector<char>rd(m,0),tl(m,0);vector<vector<M>>Q(m);
    #pragma omp parallel for schedule(dynamic,64)
    for(int x=0;x<m;x++){Q[x]=ms(A[x],var);tl[x]=TL(A[x],N);for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=A[x].i[l-1];if(i<s&&s<=i+l)K++,mn=min(mn,l);}if(K&&mn!=N-K+1)continue;int d=N+1-K;for(int q:{s-d,s+d}){if(q<=0||q>N+1)continue;L r;memset(&r,255,sizeof r);for(int l=1;l<=N;l++){int i=A[x].i[l-1],j=i+l,b=i+(i>=s),e=j+(j>=s);r.i[e-b-1]=b;}r.i[d-1]=min(s,q);Adj h(N+2);for(int l=1;l<=N+1;l++){int i=r.i[l-1];h[i].push_back(i+l);h[i+l].push_back(i);}if(code(h,0,-1)!=Tc)continue;rd[x]|=TL(r,N+1)?3:1;}}}
    auto near=[&](int x,int y){M e=eq(A[x],A[y]);for(M p:Q[x])for(M r:Q[y])if(N-__builtin_popcount(e|(p&r))<=J)return true;return false;};
    printf("  minus leaf: %s lines %d",s.c_str(),m);for(int R=0;R<2;R++){vector<int>un,fr;vector<long>cnt;long tot=0;for(int x=0;x<m;x++){if(!R||tl[x])tot++;(rd[x]>>R&1?fr:un).push_back(x);}
      printf(" | %s %ld: steps",R?"TL":"any",tot);long done=0;int k=0;while(1){long q=0;for(int x:fr)q+=!R||tl[x];done+=q;printf(" %d:%ld",k++,q);if(done==tot||fr.empty())break;vector<char>hit(un.size(),0);
        #pragma omp parallel for schedule(dynamic,16)
        for(size_t i=0;i<un.size();i++)for(int f:fr)if(near(un[i],f)){hit[i]=1;break;}vector<int>u2,f2;for(size_t i=0;i<un.size();i++)(hit[i]?f2:u2).push_back(un[i]);un=u2;fr=f2;}
      if(done<tot)printf(" NEVER:%ld",tot-done);}puts("");fflush(stdout);}}}
