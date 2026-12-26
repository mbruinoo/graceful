// Second program for the exact tables (words of class K up to 25 nodes; made by another program). Only the "met" entries are used in the argument, so only they are checked:
// an entry (w,p,q) counts as shown if it follows by the joining rule from two entries shown before, or by reversal / inside out from one shown before, or if a search finds a labelling, which is then tested from the definition.
// usage: recheck TABDIR n1 n2 threads     (entries below n1 are taken as shown; run 1 25 for everything)
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std;typedef unsigned long long U;typedef unsigned u32;
struct Rec{U z;int A,B,L;vector<u32> t,ok;};vector<vector<Rec>> tab(26);vector<unordered_map<U,int>> ix(26);
int sz(U z,int L){int n=0;for(int i=0;i<L;i++)n+=1+(z>>(2*i)&3);return n;}
struct Lob{int n=0;vector<int> par,col;int c[2]={0,0},first,last;Lob(U z,int L){int pr=-1;for(int i=L-1;i>=0;i--){int l=z>>(2*i)&3,s=(L-1-i)&1;int v=add(s,pr);if(pr<0)first=v;last=pr=v;for(int k=0;k<l;k++)v=add(1-col[v],v);}}int add(int s,int p){par.push_back(p);col.push_back(s);c[s]++;return n++;}};
// search: edge sums from the top down, places kept in a table side x place
struct Seek{const Lob&T;vector<vector<int>> nb;vector<int> at;vector<int> who[2];U sums=0;long left;mt19937&g;Seek(const Lob&t,mt19937&g_):T(t),nb(t.n),g(g_){for(int v=1;v<t.n;v++){nb[v].push_back(t.par[v]);nb[t.par[v]].push_back(v);}}
 bool set1(int v,int x){if(x<0||x>=T.c[T.col[v]]||who[T.col[v]][x]>=0)return false;U a=0;for(int u:nb[v])if(at[u]>=0){U b=1ull<<(x+at[u]);if((sums|a)&b)return false;a|=b;}sums|=a;at[v]=x;who[T.col[v]][x]=v;return true;}
 void off(int v){int x=at[v];who[T.col[v]][x]=-1;at[v]=-1;for(int u:nb[v])if(at[u]>=0)sums&=~(1ull<<(x+at[u]));}
 bool go(int h){while(h>=0&&(sums>>h&1))h--;if(h<0){for(int v=0;v<T.n;v++)if(at[v]<0)return false;return true;}if(--left<0)return false;vector<array<int,4>> m;for(int x=0;x<T.c[0];x++){int y=h-x;if(y<0||y>=T.c[1])continue;int a=who[0][x],b=who[1][y];if(a>=0&&b>=0)continue;if(a>=0){for(int u:nb[a])if(at[u]<0)m.push_back({u,y,-1,0});}else if(b>=0){for(int u:nb[b])if(at[u]<0)m.push_back({u,x,-1,0});}else for(int v=1;v<T.n;v++){int u=T.par[v];if(at[v]<0&&at[u]<0){if(T.col[v]==0)m.push_back({v,x,u,y});else m.push_back({u,x,v,y});}}}
  shuffle(m.begin(),m.end(),g);for(auto&k:m){if(!set1(k[0],k[1]))continue;if(k[2]<0){if(go(h-1))return true;}else if(set1(k[2],k[3])){if(go(h-1))return true;off(k[2]);}off(k[0]);if(left<0)return false;}return false;}
 bool run(int p,int q,long lim,int tries){while(tries--){at.assign(T.n,-1);for(int s=0;s<2;s++)who[s].assign(T.c[s],-1);sums=0;left=lim;if(!set1(T.first,p))return false;if(T.n>1&&T.last!=T.first&&!set1(T.last,q))return false;if(go(T.n-2)){set<pair<int,int>> P;set<int> D;for(int v=0;v<T.n;v++){P.insert({T.col[v],at[v]});if(v)D.insert(at[v]+at[T.par[v]]);}if((int)P.size()!=T.n||(int)D.size()!=T.n-1||(T.n>1&&(*D.begin()!=0||*D.rbegin()!=T.n-2))||at[T.first]!=p||at[T.last]!=q)abort();return true;}}return false;}};
int main(int c,char**v){int n1=atoi(v[2]),n2=atoi(v[3]),th=atoi(v[4]);for(int n=1;n<=n2;n++){ifstream f(string(v[1])+"/L"+to_string(n),ios::binary);U z;int A;while(f.read((char*)&z,8)){f.read((char*)&A,4);Rec r;r.z=z;r.A=A;r.L=(63-__builtin_clzll(z))/2;int g[2]={0,0};for(int i=0;i<r.L;i++){int l=z>>(2*(r.L-1-i))&3;g[i&1]+=1+(l==2);g[1-(i&1)]+=l>0;}r.B=g[(r.L-1)&1];if(g[0]!=A||g[0]+g[1]!=n)abort();r.t.resize(A);f.read((char*)r.t.data(),4*A);r.ok.assign(A,0);if(n<n1)r.ok=r.t;ix[n][z]=tab[n].size();tab[n].push_back(r);}}
 for(int n=n1;n<=n2;n++){atomic<size_t> nx{0};atomic<long> tot{0},byc{0},sea{0},bad{0},more{0};auto&W=tab[n];vector<char> todo(W.size(),0);
  auto par=[&](auto fn){nx=0;vector<thread> ts;for(int t=0;t<th;t++)ts.emplace_back([&,t]{mt19937 g(n*100+t);while(true){size_t i=nx.fetch_add(64);if(i>=W.size())break;for(size_t j=i;j<min(W.size(),i+64);j++)fn(W[j],j,g);}});for(auto&t:ts)t.join();};
  auto rv=[](U z,int L){U r=1;for(int i=0;i<L;i++)r=r<<2|(z>>(2*i)&3);return r;};
  par([&](Rec&r,size_t,mt19937&){int s=(r.L-1)&1;vector<u32> m(r.A,0);int nx1=0,g[2]={0,0};for(int l=1;l<r.L;l++){int q=r.z>>(2*(r.L-l))&3;g[(l-1)&1]+=1+(q==2);g[l&1]+=q>0;nx1+=1+q;const Rec&x=tab[nx1][ix[nx1].at(r.z>>(2*(r.L-l)))],&y=tab[n-nx1][ix[n-nx1].at((r.z&((1ull<<(2*(r.L-l)))-1))|1ull<<(2*(r.L-l)))];for(int p=0;p<x.A;p++)for(int d=0;d<x.B&&d<y.A;d++)if(x.ok[p]>>(x.B-1-d)&1)m[p]|=y.ok[d]<<g[s];
     }
    // the other order of joining (first piece on the high places) is the same rule inside out
    vector<u32> f(r.A,0);for(int p=0;p<r.A;p++)for(int q=0;q<r.B;q++)if(m[r.A-1-p]>>(r.B-1-q)&1)f[p]|=1u<<q;for(int p=0;p<r.A;p++){m[p]|=f[p];if(m[p]&~r.t[p])more++;r.ok[p]=m[p]&r.t[p];byc+=__builtin_popcount(r.ok[p]);tot+=__builtin_popcount(r.t[p]);}});
  par([&](Rec&r,size_t j,mt19937&g){U b=rv(r.z,r.L);if(b<r.z)return;Rec&o=W[ix[n].at(b)];unique_ptr<Lob> T;unique_ptr<Seek> S;auto have=[&](int p,int q){return (r.ok[p]>>q&1)||(r.ok[r.A-1-p]>>(r.B-1-q)&1)||(o.ok[q]>>p&1)||(o.ok[r.B-1-q]>>(r.A-1-p)&1);};for(int p=0;p<r.A;p++)for(int q=0;q<r.B;q++)if((r.t[p]>>q&1)){if(!have(p,q)){if(!T){T.reset(new Lob(r.z,r.L));S.reset(new Seek(*T,g));}bool y=false;for(long L=200;L<=4000000&&!y;L*=4)y=S->run(p,q,L,L<1000?8:20);sea++;if(!y){bad++;continue;}}r.ok[p]|=1u<<q;}
    for(int p=0;p<r.A;p++)for(int q=0;q<r.B;q++)if(r.ok[p]>>q&1)o.ok[q]|=1u<<p;});
  long miss=0;for(auto&r:W)for(int p=0;p<r.A;p++)miss+=__builtin_popcount(r.t[p]&~r.ok[p]);
  printf("n=%d words %zu, entries met %ld: by joining %ld, searches %ld, not shown %ld (entries missing after reversal %ld); joined but not in the table %ld\n",n,W.size(),(long)tot,(long)byc,(long)sea,(long)bad,miss,(long)more);fflush(stdout);}}
