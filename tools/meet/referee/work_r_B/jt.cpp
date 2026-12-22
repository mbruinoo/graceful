// jt.cpp n < CODES : codes (y = [], a = {}) of trees on n nodes, one per line.  Goes through every graceful line on n nodes with deg v >= 3 and prints the codes that have ONE line in which
// y and a both come off alone.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef unsigned long long U;
static inline U mx(U x){x^=x>>31;x*=0x7fb5d329728ea185ULL;x^=x>>27;x*=0x81dadef4bc2dd44dULL;return x^(x>>33);}
int n,N; unordered_map<U,int> M; vector<string> S; vector<char> hit;
U hs(const int*ord,const int*par,int y,int a){U h[20];for(int i=0;i<n;i++)h[i]=i==y?0x999:i==a?0x777777:0x51ed27;for(int i=n-1;i>=0;i--){int u=ord[i];h[u]=mx(h[u]+0x1234567890abcdULL);if(i)h[par[u]]+=mx(h[u]^0x5555);}return h[0];}
struct W{int lo[20],p[20],deg0=0;unsigned over[21];
 int f(int x){while(p[x]!=x)x=p[x];return x;}
 void line(){if(deg0<3)return;int c[20],q[20],m=0;for(int s=1;s<=N;s++){unsigned o=over[s]&(s<N?over[s+1]:0u);int k=__builtin_popcount(o);if(o!=(((1u<<k)-1)<<(N-k))||k==N)continue;int D=N-k,w=lo[D]==s?s+D:lo[D]+D==s?lo[D]:-1;if(w<=0)continue;
   int d=0;for(int l=1;l<=N;l++)d+=(lo[l]==s||lo[l]+l==s);if(d==1){c[m]=s;q[m++]=w;}}
  if(m<2)return;bool g=false;for(int i=1;i<m;i++)g|=q[i]!=q[0];if(!g)return;
  int a[20][20],d[20]={0},ord[20],par[20];for(int l=1;l<=N;l++){int i=lo[l];a[i][d[i]++]=i+l;a[i+l][d[i+l]++]=i;}
  int z=0;ord[z++]=0;par[0]=-1;for(int i=0;i<z;i++){int u=ord[i];for(int j=0;j<d[u];j++){int w=a[u][j];if(w!=par[u]){par[w]=u;ord[z++]=w;}}}
  for(int i=0;i<m;i++)if(d[q[i]]>=3)for(int j=0;j<m;j++)if(q[i]!=q[j]){auto t=M.find(hs(ord,par,c[i],c[j]));if(t!=M.end())hit[t->second]=1;}}
 void rec(int l){if(!l){line();return;}if(deg0+l<3)return;for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;for(int g=i+1;g<=i+l;g++)over[g]|=1u<<(l-1);if(!i)deg0++;
   rec(l-1);if(!i)deg0--;for(int g=i+1;g<=i+l;g++)over[g]&=~(1u<<(l-1));p[x]=x;}}};
int main(int c,char**v){n=atoi(v[1]);N=n-1;string s;while(cin>>s){vector<int>P,st;int y=-1,a=-1;for(char h:s){if(h=='('||h=='['||h=='{'){if(h=='[')y=P.size();if(h=='{')a=P.size();P.push_back(st.empty()?-1:st.back());st.push_back(P.size()-1);}else st.pop_back();}
   int ord[20];iota(ord,ord+n,0);if((int)P.size()!=n){puts("SIZE");return 1;}if(!M.emplace(hs(ord,P.data(),y,a),S.size()).second){puts("COLLISION");return 1;}S.push_back(s);}
 hit.assign(S.size(),0);atomic<int>job{0};vector<thread>T;for(int t=0;t<4;t++)T.emplace_back([&]{W w;while(1){int z=job++;if(z>=24)break;for(int i=0;i<n;i++)w.p[i]=i;memset(w.over,0,sizeof w.over);w.deg0=0;int st[4]={0,z%2,z/2%3,z/6};bool ok=true;
   for(int q=0;q<4;q++){int l=N-q,a=w.f(st[q]),b=w.f(st[q]+l);if(a==b){ok=false;break;}w.p[a]=b;w.lo[l]=st[q];if(!st[q])w.deg0++;for(int g=st[q]+1;g<=st[q]+l;g++)w.over[g]|=1u<<(l-1);}if(ok)w.rec(N-4);}});for(auto&t:T)t.join();
 for(size_t i=0;i<S.size();i++)if(hit[i])puts(S[i].c_str());}
