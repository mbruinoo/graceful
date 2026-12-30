// Search a labelling of a given tree that obeys a slicing rule at every slice. Usage: ./big rule n count seed seconds shape
// rule bits: 1 star leaves consecutive; 2 rest's lengths at most 2 runs; 4 rest's numbers at most 2 blocks. Failure to find is not a NO.
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 M; mt19937_64 rg; const M I=1;
int n,rule; vector<vector<int>> g;
int runs(M x){M y=x&~(x<<1);return __builtin_popcountll((uint64_t)y)+__builtin_popcountll((uint64_t)(y>>64));}
struct St{int p,c;vector<int> L;}; vector<St> build; vector<int> lab; long long budget;
vector<int> bfs(int s,vector<char>&in){vector<int> d(n,-1),q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int w:g[q[i]])if(in[w]&&d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}return d;}
bool order(){vector<char> in(n,1);build.clear();for(;;){int s=0;while(!in[s])s++;auto d=bfs(s,in);int x=max_element(d.begin(),d.end())-d.begin();d=bfs(x,in);int y=max_element(d.begin(),d.end())-d.begin(),D=d[y];auto e=bfs(y,in);
  auto deg=[&](int v){int c=0;for(int w:g[v])c+=in[w];return c;};
  if(D<=2){St b;b.p=-1;b.c=-1;for(int v=0;v<n;v++)if(in[v]&&(D<2||deg(v)>1)&&b.c<0)b.c=v;for(int w:g[b.c])if(in[w])b.L.push_back(w);build.push_back(b);break;}
  vector<int> E;for(int v=0;v<n;v++)if(in[v]&&(d[v]==D||e[v]==D))E.push_back(v);int l=E[rg()%E.size()];St b;for(int w:g[l])if(in[w])b.c=w;for(int w:g[b.c])if(in[w]){if(deg(w)==1)b.L.push_back(w);else b.p=w;}for(int v:b.L)in[v]=0;in[b.c]=0;build.push_back(b);}
 reverse(build.begin(),build.end());return true;}
bool okm(M N,M E){return !((rule&2)&&runs(E)>2)&&!((rule&4)&&runs(N)>2);}
bool rec(size_t i,M N,M E){if(i==build.size())return true;if(--budget<0)return false;auto&b=build[i];int k=b.L.size();vector<array<int,3>> mv;
 for(int c=0;c<n;c++){if(N>>c&1)continue;M E1=E;if(b.p>=0){int l=abs(c-lab[b.p]);if(E>>l&1)continue;E1|=I<<l;}
  if(!k){if(okm(N|I<<c,E1))mv.push_back({c,-1,0});continue;}
  if(rule&1||k==1){for(int s=0;s+k<=n;s++){M R=((I<<k)-1)<<s;if((N&R)||(R>>c&1))continue;int lo=s>c?s-c:c-(s+k-1);M F=((I<<k)-1)<<lo;if(E1&F)continue;if(okm(N|I<<c|R,E1|F))mv.push_back({c,s,0});}}
  else for(int t=0;t<12;t++)mv.push_back({c,-2,(int)(rg()&0x7fffffff)});}
 shuffle(mv.begin(),mv.end(),rg);
 for(auto&m:mv){int c=m[0];M N1=N|I<<c,E1=E;if(b.p>=0)E1|=I<<abs(c-lab[b.p]);lab[b.c]=c;
  if(m[1]>=0){for(int j=0;j<k;j++){lab[b.L[j]]=m[1]+j;N1|=I<<(m[1]+j);E1|=I<<abs(m[1]+j-c);}}
  else if(m[1]==-2){mt19937 r2(m[2]);vector<int> o;for(int x=0;x<n;x++)if(!(N1>>x&1))o.push_back(x);shuffle(o.begin(),o.end(),r2);int j=0;for(int x:o){if(j==k)break;int l=abs(x-c);if(E1>>l&1)continue;E1|=I<<l;N1|=I<<x;lab[b.L[j++]]=x;}if(j<k||!okm(N1,E1))continue;}
  if(rec(i+1,N1,E1))return true;if(budget<0)return false;}
 return false;}
int main(int ac,char**av){rule=atoi(av[1]);n=atoi(av[2]);int cnt=atoi(av[3]);rg.seed(atoi(av[4]));double T=atof(av[5]);string sh=av[6];int ok=0;string bad;for(int q=0;q<cnt;q++){g.assign(n,{});
  auto ad=[&](int a,int b){g[a].push_back(b);g[b].push_back(a);};
  if(sh=="prufer"){vector<int> P(n-2),d(n,1);for(int&x:P){x=rg()%n;d[x]++;}set<int> L;for(int i=0;i<n;i++)if(d[i]==1)L.insert(i);for(int x:P){int l=*L.begin();L.erase(L.begin());ad(l,x);if(--d[x]==1)L.insert(x);}ad(*L.begin(),*L.rbegin());}
  else if(sh=="spider2"){for(int i=1;i<n;i++)ad(i,i%2?0:i-1);}
  else if(sh=="spider3"){for(int i=1;i<n;i++)ad(i,i%3==1?0:i-1);}
  else if(sh=="binary"){for(int i=1;i<n;i++)ad(i,(i-1)/2);}
  else if(sh=="path"){for(int i=1;i<n;i++)ad(i,i-1);}
  else if(sh=="comb"){for(int i=1;i<n;i++)ad(i,i%2?i-1:i-2);}
  lab.assign(n,-1);auto t0=chrono::steady_clock::now();bool f=false;while(!f&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){order();budget=20000;f=rec(0,0,0);}
  if(f){vector<int> s(n),e(n);for(int v=0;v<n;v++){assert(!s[lab[v]]++);for(int w:g[v])if(w>v)assert(!e[abs(lab[v]-lab[w])]++);}ok++;}}
 printf("rule %d n %d %s: found %d of %d\n",rule,n,sh.c_str(),ok,cnt);}
