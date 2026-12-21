// depth.cpp: how far single peels (T1) can continue after a prescribed first leaf, over ALL graceful lines.
// For a graceful line L of T and a leaf a1 that peels from L, depth(L,a1) = 1 + the longest run of further single
// peels (any leaves, any order) starting from L - a1. depth = M-2 means a T2-only chain from one edge whose LAST
// insert is a1. For every (T, a1) the maximum over lines is recorded.
// usage: python3 ../gentrees.py M | ./depth M [THREADS]      env VERB=1 lists the (T,a1) with the smallest maxima
#include <bits/stdc++.h>
using namespace std;
int M;
struct UF { vector<int> p, s; vector<pair<int,int>> hist; void init(int n){p.resize(n);s.assign(n,1);iota(p.begin(),p.end(),0);hist.clear();}
  int f(int x){ while(p[x]!=x) x=p[x]; return x; }
  bool un(int a,int b){ a=f(a); b=f(b); if(a==b) return false; if(s[a]<s[b]) swap(a,b); p[b]=a; s[a]+=s[b]; hist.push_back({a,b}); return true; }
  void undo(){ auto [a,b]=hist.back(); hist.pop_back(); p[b]=b; s[a]-=s[b]; } };
static string encM(int r,int par,const vector<vector<int>>&A,int mark){ vector<string> c; for(int y:A[r]) if(y!=par) c.push_back(encM(y,r,A,mark)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
struct Worker { UF uf; int pos[40]; unordered_map<string,int> best; long lines=0;
  vector<vector<int>> A; vector<int> slot; vector<char> pres; unordered_map<unsigned,int> memo;
  bool peelable(int x){ int px=-1, deg=0; for(int y:A[x]) if(pres[y]){deg++; px=y;} if(deg!=1) return false;
    int s=slot[x], d=abs(s-slot[px]);
    for(int u=0;u<M;u++) if(pres[u] && u!=x) for(int w:A[u]) if(u<w && pres[w] && w!=x){ int a=min(slot[u],slot[w]), b=max(slot[u],slot[w]); if((b-a>d)!=(a<s&&s<b)) return false; }
    return true; }
  int more(unsigned mask,int nn){ if(nn<=2) return 0; auto it=memo.find(mask); if(it!=memo.end()) return it->second; int r=0;
    for(int x=0;x<M && r<nn-2;x++) if(pres[x] && peelable(x)){ int s=slot[x]; pres[x]=0; for(int u=0;u<M;u++) if(pres[u]&&slot[u]>s) slot[u]--;
        r=max(r,1+more(mask&~(1u<<x),nn-1)); for(int u=0;u<M;u++) if(pres[u]&&slot[u]>=s) slot[u]++; pres[x]=1; slot[x]=s; }
    memo[mask]=r; return r; }
  void leaf(){ lines++; A.assign(M,{}); for(int d=1;d<M;d++){ A[pos[d]].push_back(pos[d]+d); A[pos[d]+d].push_back(pos[d]); }
    slot.resize(M); iota(slot.begin(),slot.end(),0); pres.assign(M,1); memo.clear(); unsigned full=(M==32)?~0u:((1u<<M)-1);
    for(int x=0;x<M;x++) if(peelable(x)){ string key=encM(x,-1,A,-1); auto it=best.find(key); int cur= it==best.end()? 0 : it->second; if(cur==M-2) continue;
        int s=slot[x]; pres[x]=0; for(int u=0;u<M;u++) if(pres[u]&&slot[u]>s) slot[u]--;
        int dd=1+more(full&~(1u<<x),M-1); for(int u=0;u<M;u++) if(pres[u]&&slot[u]>=s) slot[u]++; pres[x]=1; slot[x]=s;
        if(dd>cur) best[key]=dd; } }
  void rec(int d){ if(d==0){ leaf(); return; } for(int a=0;a+d<=M-1;a++){ if(uf.un(a,a+d)){ pos[d]=a; rec(d-1); uf.undo(); } } }
};
int main(int argc,char**argv){ M=atoi(argv[1]); int TH= argc>2? atoi(argv[2]) : 4; bool verb=getenv("VERB")!=nullptr;
  vector<vector<int>> pre; int DEP=min(M-2,5);
  { UF u; u.init(M); int p[40];
    function<void(int)> go=[&](int d){ if(d==M-1-DEP || d==0){ vector<int> v; for(int e=M-1;e>d;e--) v.push_back(p[e]); pre.push_back(v); return; }
      for(int a=0;a+d<=M-1;a++){ if((d==M-1||d==M-2) && a!=0) continue; if(u.un(a,a+d)){ p[d]=a; go(d-1); u.undo(); } } };
    go(M-1); }
  atomic<size_t> nxt(0); vector<Worker> W(TH); vector<thread> T;
  for(int t=0;t<TH;t++) T.emplace_back([&,t]{ Worker&w=W[t]; while(true){ size_t i=nxt++; if(i>=pre.size()) break; w.uf.init(M);
      int d=M-1; bool ok=true; for(int a:pre[i]){ w.pos[d]=a; if(!w.uf.un(a,a+d)) ok=false; d--; } if(ok) w.rec(d); } });
  for(auto&t:T) t.join();
  unordered_map<string,int> best; long lines=0; for(auto&w:W){ lines+=w.lines; for(auto&p:w.best) best[p.first]=max(best[p.first],p.second); }
  // phase B: every (T, leaf orbit)
  string line; map<int,long> hist; long cases=0, trees=0, treesFull=0; vector<pair<int,string>> low;
  while(getline(cin,line)){ if(line.empty()) continue; stringstream ss(line); vector<vector<int>> A(M); int a,b; while(ss>>a>>b){A[a].push_back(b);A[b].push_back(a);} trees++;
    set<string> seen; bool allFull=true;
    for(int x=0;x<M;x++) if(A[x].size()==1){ string key=encM(x,-1,A,-1); if(seen.count(key)) continue; seen.insert(key); cases++;
      int v= best.count(key)? best[key] : 0; hist[v]++; if(v<M-2){ allFull=false; low.push_back({v,line+"  leaf "+to_string(x)}); } }
    if(allFull) treesFull++; }
  printf("M=%d lines %ld trees %ld | (T,leaf) orbits %ld | max depth histogram:",M,lines,trees,cases); for(auto&p:hist) printf(" %d:%ld",p.first,p.second);
  printf(" | trees where every leaf can be the last insert of a T2-only chain: %ld\n",treesFull);
  sort(low.begin(),low.end()); if(verb) for(auto&p:low) printf("  depth %d  %s\n",p.first,p.second.c_str()); else for(size_t i=0;i<low.size()&&i<5;i++) printf("  depth %d  %s\n",low[i].first,low[i].second.c_str());
}
