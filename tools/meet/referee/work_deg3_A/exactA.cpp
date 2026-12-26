// complete search for a word and pair with memory of failed states: tells IMPOSSIBLE or shows a labelling
// state after the sums 0..s-1: which nodes are placed, places taken, places of placed nodes that still have an unplaced neighbour, sums already used beyond s (128-bit key)
#include "ra.h"
struct H{size_t operator()(const pair<u64,u64>&k)const{return k.first;}};
struct Ex{Sol S;unordered_set<pair<u64,u64>,H>bad;u64 rz1[64][65],rz2[64][65],st=0,cap;bool full=false;Ex(const G&g,u64 cap_):S(g),cap(cap_){mt19937_64 r(5);for(auto&a:rz1)for(auto&x:a)x=r();for(auto&a:rz2)for(auto&x:a)x=r();S.used.assign(g.E.size()+1,0);S.m=g.E.size();S.sumprune=true;}
 pair<u64,u64> key(){u64 a=0,b=0;const G&g=S.g;for(int v=0;v<g.n;v++)if(S.pl[v]>=0){int t=S.open[v]?S.pl[v]:40;a^=rz1[v][t];b^=rz2[v][t];}for(int s=0;s<2;s++)for(int p=0;p<g.cnt[s];p++)if(S.at[s][p]>=0){a^=rz1[62+s][p];b^=rz2[62+s][p];}for(int t=0;t<S.m;t++)if(S.used[t]){a^=rz1[60][t];b^=rz2[60][t];}return {a,b};}
 bool rec(int s){while(s<S.m&&S.used[s])s++;if(s==S.m)return true;if(S.m-s>=2&&!S.sumok(s))return false;auto k=key();if(bad.count(k))return false;st++;const G&g=S.g;
  // a full node may not block: nothing more to test; try all edges of sum s
  auto two=[&](int a,int pa,int b,int pb){vector<int>m1,m2;S.put(a,pa);bool r=false;if(S.mark(a,s,m1)){if(b>=0){S.put(b,pb);if(S.mark(b,s,m2)){r=S.used[s]&&rec(s+1);if(r)return true;for(int x:m2)S.used[x]=0;}S.un(b);}else{r=S.used[s]&&rec(s+1);if(r)return true;}for(int x:m1)S.used[x]=0;}S.un(a);return false;};
  auto twin=[&](int v){if(g.adj[v].size()!=1||S.issp(v))return false;for(int u:g.adj[g.adj[v][0]])if(u<v&&g.adj[u].size()==1&&!S.issp(u)&&S.pl[u]<0)return true;return false;};
  for(int i=0;i<=s;i++){if(i>=g.cnt[0]||s-i>=g.cnt[1])continue;int a=S.at[0][i],b=S.at[1][s-i];if(a>=0&&b>=0)continue;
   if(a>=0){for(int v:g.adj[a])if(S.pl[v]<0&&S.can(v,s-i)&&!twin(v)&&two(v,s-i,-1,0))return true;}
   else if(b>=0){for(int v:g.adj[b])if(S.pl[v]<0&&S.can(v,i)&&!twin(v)&&two(v,i,-1,0))return true;}
   else for(auto&e:g.E){int u=e.first,v=e.second;if(g.side[u])swap(u,v);if(S.pl[u]<0&&S.pl[v]<0&&S.can(u,i)&&S.can(v,s-i)&&!twin(u)&&!twin(v)&&two(u,i,v,s-i))return true;}}
  if(bad.size()<cap)bad.insert(k);else full=true;return false;}};
int main(int c,char**v){u64 cap=atol(v[1]);vector<tuple<W,int,int>>J;string x;int p,q;while(cin>>x>>p>>q)J.push_back({S2W(x),p,q});mutex mu;atomic<u64>im{0},ok{0};par(J.size(),c>2?atoi(v[2]):4,[&](int,u64 a,u64){auto&[w,p,q]=J[a];G g;auto fl=g.strand(w,0);Ex E(g,cap);E.S.require(fl.first,p);E.S.require(fl.second,q);bool r=E.rec(0);if(r&&!good(g,E.S.pl))abort();lock_guard<mutex>l(mu);(r?ok:im)++;if(!r||c>3)printf("%s %s %d %d (%lu states)\n",r?"labelled":"IMPOSSIBLE",W2S(w).c_str(),p,q,E.st);fflush(stdout);},1);fprintf(stderr,"labelled %lu impossible %lu\n",ok.load(),im.load());}
