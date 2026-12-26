// Second program. Shares no code with blocks.cpp / step.cpp / brute.cpp. It is told a list of states and of pairs of end places (output of step.cpp, as text) and checks the all-sizes step again
// with explicit witnesses: each block it uses is a labelling it has found itself (search by PLACES from the top sum down, not by sums from below) and tested.
// It proves nothing "impossible"; it only needs blocks that exist.   usage: witness FILE threads
//   With lines  H x y s p q  (names of blocks, made by HINTS=file ./core ..) only those are tried and only the pairs P are asked: finishes in about a minute.
//   FILE lines:  K s a b   (kept state)    P s p q   (pair of end places)
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <array>
#include <map>
#include <unordered_map>
#include <set>
#include <mutex>
#include <shared_mutex>
#include <thread>
#include <atomic>
#include <fstream>
#include <sstream>
#include <iostream>
#include <random>
#include <algorithm>
using namespace std;
struct Forest{ int n=0; vector<int> col,par; int first[2],last[2]; int cnt[2]={0,0}; int node(int c,int p){col.push_back(c);par.push_back(p);cnt[c]++;return n++;}
  Forest(const string&l,const string&r,int s){ const string*w[2]={&l,&r}; for(int t=0;t<2;t++){ int c=t?s:0,prev=-1; for(size_t i=0;i<w[t]->size();i++,c^=1){ int v=node(c,prev); if(!i)first[t]=v; last[t]=prev=v; int d=(*w[t])[i]-'0'; int u=v; for(int z=0;z<d;z++)u=node(col[u]^1,u); } } } };
int size(const string&w){int n=0;for(char c:w)n+=c-'0'+1;return n;}
set<string> Hint; bool hinted=false; // names of blocks to try, from core.cpp (HINTS=file); the block itself is searched and tested here
set<array<int,3>> Kept; vector<array<int,3>> Kl,Pl;
// find places for a block: first nodes on f0,f1; edge sums inside = {0..k-3}; end state in Kept and accepted by the filter
struct Finder{ Forest F; vector<vector<int>> adj; vector<int> at; vector<char> busy[2],sum; int k; long budget; mt19937&g; const set<array<int,3>>&ok; int s2; array<int,3> res;
  Finder(const string&l,const string&r,int s,mt19937&g_,const set<array<int,3>>&o):F(l,r,s),adj(F.n),at(F.n,-1),sum(F.n+40,0),k(F.n),g(g_),ok(o){ busy[0].assign(F.cnt[0],0);busy[1].assign(F.cnt[1],0);for(int v=0;v<F.n;v++)if(F.par[v]>=0){adj[v].push_back(F.par[v]);adj[F.par[v]].push_back(v);} s2=(s+l.size()+r.size())%2; }
  bool lay(int v,int x,vector<int>&tr){ if(x<0||x>=F.cnt[F.col[v]]||busy[F.col[v]][x])return false; at[v]=x;busy[F.col[v]][x]=1; for(int u:adj[v])if(at[u]>=0){int q=x+at[u];if(q>k-3||sum[q]){lift(v,tr);return false;}sum[q]=1;tr.push_back(q);} return true; }
  void lift(int v,vector<int>&tr){ for(int q:tr)sum[q]=0;tr.clear();busy[F.col[v]][at[v]]=0;at[v]=-1; }
  bool dfs(int hi){ if(--budget<0)return false; while(hi>=0&&sum[hi])hi--; if(hi<0){ for(int v=0;v<k;v++)if(at[v]<0)return false; res={s2,F.cnt[F.col[F.last[0]]]-1-at[F.last[0]],F.cnt[F.col[F.last[1]]]-1-at[F.last[1]]}; return ok.count(res)>0; }
    vector<array<int,4>> mv; for(int v=0;v<k;v++)for(int u:adj[v]){ if(at[u]>=0&&at[v]<0)mv.push_back({v,hi-at[u],-1,0}); else if(u<v&&at[u]<0&&at[v]<0)for(int x=max(0,hi-F.cnt[F.col[u]]+1);x<F.cnt[F.col[v]]&&x<=hi;x++)mv.push_back({v,x,u,hi-x}); }
    shuffle(mv.begin(),mv.end(),g); for(auto&m:mv){ vector<int> a,b; if(!lay(m[0],m[1],a))continue; if(m[2]>=0){ if(lay(m[2],m[3],b)){ if(dfs(hi))return true; if(b.size()||at[m[2]]>=0)lift(m[2],b);} } else if(dfs(hi))return true; lift(m[0],a); if(budget<0)return false; } return false; }
  bool go(int f0,int f1,long b){ for(int t=0;t<6;t++){ fill(at.begin(),at.end(),-1);for(int c=0;c<2;c++)fill(busy[c].begin(),busy[c].end(),0);fill(sum.begin(),sum.end(),0); vector<int> a,c; if(!lay(F.first[0],f0,a)||!lay(F.first[1],f1,c))return false; budget=b; if(dfs(k-3))return test(f0,f1); if(budget>=0)return false; } return false; }
  bool test(int f0,int f1){ set<pair<int,int>> pl;set<int> sm;int e=0;for(int v=0;v<k;v++){if(at[v]<0||at[v]>=F.cnt[F.col[v]])abort();pl.insert({F.col[v],at[v]});if(F.par[v]>=0){sm.insert(at[v]+at[F.par[v]]);e++;}} if((int)pl.size()!=k||e!=k-2||(int)sm.size()!=e||*sm.begin()!=0||*sm.rbegin()!=k-3||at[F.first[0]]!=f0||at[F.first[1]]!=f1)abort(); return true; } };
unordered_map<string,signed char> memo; shared_mutex mm; atomic<long> found{0};
// is there a block (l,r) from first places f0,f1 into Kept?
bool block(const string&l,const string&r,int s,int f0,int f1,mt19937&g,long b){ string key=l+"/"+r+char('0'+s)+char('a'+f0)+char('a'+f1); {shared_lock<shared_mutex> x(mm);auto it=memo.find(key);if(it!=memo.end()&&(it->second==1||(!hinted&&it->second*-1>=(b>5000?2:1)*1)))return it->second==1;} Finder F(l,r,s,g,Kept); bool y=F.go(f0,f1,b); unique_lock<shared_mutex> x(mm); memo[key]=y?1:(b>5000?-2:-1); if(y)found++; return y; }
struct Task{int s;vector<pair<int,int>> starts;string name;};
bool okw(const string&w){return w.size()<3||w.compare(w.size()-3,3,"000");}
// the adversary: L, R read so far. true if every continuation meets a block of at most 16 nodes
bool wins(const Task&t,const string&L,const string&R,mt19937&g,string&where){ int a=size(L),b=size(R); if(a>=15&&b>=15){where=L+" / "+R;return false;} bool left=a<=b; if(left&&a>=15)left=false; if(!left&&b>=15)left=true;
  for(char c='0';c<'3';c++){ string N=(left?L:R)+c; if(!okw(N))continue; const string&O=left?R:L; bool y=false; int nn=size(N); for(int pass=0;pass<2&&!y;pass++)for(size_t z=O.size();z>=1&&!y;z--){ string o=O.substr(0,z); int k=nn+size(o); if(k>16)continue; if(hinted){for(auto&f:t.starts){if(y)break;const string&x1=left?N:o,&y1=left?o:N;if(Hint.count(x1+" "+y1+" "+to_string(t.s)+" "+to_string(f.first)+" "+to_string(f.second)))for(long b=3000;b<=3000000&&!y;b*=10)y=block(x1,y1,t.s,f.first,f.second,g,b);}continue;} if(pass&&k<9)continue; for(auto&f:t.starts){ if(y)break; y=block(left?N:o,left?o:N,t.s,f.first,f.second,g,pass?60000:3000);} } if(y)continue; if(!wins(t,left?N:L,left?R:N,g,where))return false; } return true; }
int main(int c,char**v){ ifstream f(v[1]);string l;while(getline(f,l)){if(l[0]=='H'){Hint.insert(l.substr(2));hinted=true;continue;}istringstream i(l);char t;int s,a,b;if(!(i>>t>>s>>a>>b))continue;if(t=='K'){Kept.insert({s,a,b});Kl.push_back({s,a,b});}if(t=='P')Pl.push_back({s,a,b});}
  vector<Task> T;if(!hinted)for(auto&k:Kl)T.push_back({k[0],{{k[1]-1,k[2]},{k[1],k[2]-1}},"state s"+to_string(k[0])+" ("+to_string(k[1])+","+to_string(k[2])+")"});for(auto&p:Pl)T.push_back({p[0],{{p[1],p[2]}},"pair s"+to_string(p[0])+" ("+to_string(p[1])+","+to_string(p[2])+")"});
  atomic<size_t> nx{0};atomic<int> good{0},bad{0};mutex pm;vector<thread> h;for(int t=0;t<atoi(v[2]);t++)h.emplace_back([&,t]{mt19937 g(100+t);while(true){size_t i=nx++;if(i>=T.size())break;string w;if(wins(T[i],"","",g,w))good++;else{bad++;lock_guard<mutex> x(pm);printf("NOT SHOWN %s at %s\n",T[i].name.c_str(),w.c_str());fflush(stdout);}}});for(auto&x:h)x.join();
  printf("states and pairs asked %zu, shown %d, not shown %d; different blocks found and tested %ld\n",T.size(),(int)good,(int)bad,(long)found); }
