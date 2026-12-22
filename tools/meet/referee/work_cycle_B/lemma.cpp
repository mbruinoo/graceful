// Break-test of section 1 from scratch. lemma n [part parts] : every graceful line on n slots; lemma -n reps seed: random lines on n slots.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int N; vector<int> P; vector<pair<int,int>> E; mt19937 rg(1);
ll lines,cyc,uni,conv,badA,badB,badC,badMax,badConv,badDown,badUp,badId,badMom,badRoom; 
ll otherRoot[64]; bool showed=false;
static vector<int> orient(int root){ int m=N+1; vector<vector<int>> A(m); for(auto&e:E){A[e.first].push_back(e.second);A[e.second].push_back(e.first);}
  vector<int> p(m,-2),q{root}; p[root]=-1; for(size_t i=0;i<q.size();i++)for(int y:A[q[i]])if(p[y]==-2){p[y]=q[i];q.push_back(y);} return p;}
static bool graceful(const vector<int>&p,vector<int>&dep){ // from the definition: slot 0 root, N lengths all different, every slot reaches 0
  vector<char> u(N+1,0); for(int c=1;c<=N;c++){int d=abs(c-p[c]); if(p[c]<0||p[c]>N||d<1||u[d])return false; u[d]=1;}
  dep.assign(N+1,-1);dep[0]=0; for(int c=1;c<=N;c++){int x=c,s=0;while(dep[x]<0){x=p[x];if(++s>N)return false;} int t=dep[x]+s;x=c;while(dep[x]<0){dep[x]=t--;x=p[x];}} return true;}
static void degs(const vector<int>&p,vector<int>&g){g.assign(N+1,0);for(int c=1;c<=N;c++)g[c]++,g[p[c]]++;}
static vector<vector<int>> cycles(const vector<int>&pi){vector<char>s(N+1,0);vector<vector<int>>r;for(int c=1;c<=N;c++)if(!s[c]){vector<int>z;int x=c;while(!s[x]){s[x]=1;z.push_back(x);x=pi[x];}r.push_back(z);}return r;}
static void test(){ lines++; auto p=orient(0); vector<int> dep,g,pi(N+1),seen(N+1,0); if(!graceful(p,dep)){puts("enumerator broken");exit(1);} degs(p,g);
  for(int c=1;c<=N;c++){pi[c]=abs(c-p[c]); if(seen[pi[c]]++)badA++;}
  ll mom=0,rhs=(ll)N*(N+1); for(int c=1;c<=N;c++){ll e=c+p[c]-N;mom+=2*e*e;} for(int u=0;u<=N;u++)rhs+=(ll)(g[u]-2)*(2*u-N)*(2*u-N); if(mom!=rhs)badMom++;
  auto Z=cycles(pi); size_t mx=0; for(auto&z:Z)mx=max(mx,z.size()); ll S=0;for(int d:dep)S+=d;
  auto apply=[&](const vector<int>&z){auto q=p;for(int c:z)q[c]=0;return q;};
  auto check=[&](const vector<int>&z){ auto q=apply(z); vector<int> d2,g2; if(!graceful(q,d2)){badB++;return;} degs(q,g2); int up=0;for(int c:z)up+=p[c]!=0;
     if(g2[0]!=g[0]+up)badC++; for(int u=1;u<=N;u++)if(g2[u]>g[u])badC++; ll S2=0;for(int d:d2)S2+=d; if(up?S2>=S:S2!=S)badC++;
     if(g[0]==*max_element(g.begin(),g.end())&&g2[0]!=*max_element(g2.begin(),g2.end()))badMax++;
     vector<char>in(N+1,0);for(int c:z)in[c]=1; vector<int>pj(N+1);for(int c=1;c<=N;c++){pj[c]=abs(c-q[c]);if(pj[c]!=(in[c]?c:pi[c]))badId++;}
     size_t m2=0;for(auto&w:cycles(pj))m2=max(m2,w.size()); if(m2>mx)badDown++; };
  for(auto&z:Z){cyc++;check(z); int L=z.size(); int M=*max_element(z.begin(),z.end());
     if(L>1){for(int c:z)if(pi[c]==M&&c>N-M)badRoom++; if(M==N)badRoom++;}
     for(int c:z){int d=pi[c];if(p[c]!=c+d&&p[c]!=c-d)badUp++; if(d>c&&p[c]!=c+d)badRoom++;}}
  if(p[N]!=0)badRoom++;
  for(int r=0;r<2;r++){vector<int>z;for(auto&w:Z)if(rg()&1)z.insert(z.end(),w.begin(),w.end());uni++;check(z);}
  for(int r=0;r<3;r++){vector<char>in(N+1,0);vector<int>z;for(int c=1;c<=N;c++)if(rg()%3==0)in[c]=1,z.push_back(c); if(r==2){for(int c=1;c<=N;c++)in[c]=0;z.assign(1,1+rg()%N);in[z[0]]=1;}
     bool cl=true;for(int c:z)cl&=in[pi[c]]; conv++; vector<int>d; if(graceful(apply(z),d)!=cl)badConv++;}
  if(N<=8) for(int r=1;r<N;r++){ // v on an inner slot r: rehang c on r, is there a nonempty proper self-consistent use? record failure of "cycle of c -> length" 
     auto q=orient(r); vector<int>f(N+1,0);bool ok=true;for(int c=0;c<=N;c++)if(c!=r){int d=abs(c-q[c]);(void)d;} vector<int>ct(N+1,0);for(int c=0;c<=N;c++)if(c!=r)ct[abs(c-r)]++; for(int d=1;d<=N;d++)ok&=ct[d]==1; if(!ok)otherRoot[r]++; }
}
int uf[64]; 
void rec(int d){ if(!d){test();return;} int sv[64];memcpy(sv,uf,sizeof sv); for(int u=0;u+d<=N;u++){int a=uf[u],b=uf[u+d];if(a==b)continue; for(int i=0;i<=N;i++)if(uf[i]==b)uf[i]=a; E.push_back({u,u+d});rec(d-1);E.pop_back();memcpy(uf,sv,sizeof sv);} }
int main(int c,char**v){int n=atoi(v[1]); if(n>0){N=n-1;for(int i=0;i<=N;i++)uf[i]=i;rec(N);}
 else{N=-n-1;int R=atoi(v[2]);rg.seed(atoi(v[3]));while(R--){E.clear();vector<int>f(N+1);iota(f.begin(),f.end(),0);function<int(int)>F=[&](int x){while(f[x]!=x)x=f[x]=f[f[x]];return x;};
   int bias=rg()%3; for(int d=N;d;d--){vector<int>o;for(int u=0;u+d<=N;u++)if(F(u)!=F(u+d))o.push_back(u); int u=bias==0?o[rg()%o.size()]:bias==1?o[o.size()/2]:o[o.size()/2+(int)(rg()%min<size_t>(3,o.size()-o.size()/2))]; f[F(u)]=F(u+d);E.push_back({u,u+d});} test();}}
 printf("n %d lines %lld cycles %lld unions %lld nonclosed/any sets %lld | bad: a %lld b %lld c %lld maxdeg %lld identity %lld down %lld up %lld room %lld converse %lld moment %lld\n",N+1,lines,cyc,uni,conv,badA,badB,badC,badMax,badId,badDown,badUp,badRoom,badConv,badMom);}
