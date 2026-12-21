// t2vert.cpp: which (tree, vertex) pairs admit a sorted-gap leaf (T2) in SOME graceful line (not only reachable ones).
// Enumerates every graceful line on M dots (longest bracket first, union-find with rollback, one of each mirror pair)
// and, for every sorted gap, records the rooted canonical string of the tree at the vertex that takes the T2 leaf.
// The rooted string at v names both the tree and v's orbit. Output: file t2keys_M.txt, one key per line.
// (T, x) "x peels alone from some graceful line of T" (T1)  <=>  key(T - x, parent of x) is in t2keys_{|T|-1}.
// usage: ./t2vert M [THREADS]
#include <bits/stdc++.h>
using namespace std;
int M;
struct UF { vector<int> p, s; vector<pair<int,int>> hist; void init(int n){p.resize(n);s.assign(n,1);iota(p.begin(),p.end(),0);hist.clear();}
  int f(int x){ while(p[x]!=x) x=p[x]; return x; }
  bool un(int a,int b){ a=f(a); b=f(b); if(a==b) return false; if(s[a]<s[b]) swap(a,b); p[b]=a; s[a]+=s[b]; hist.push_back({a,b}); return true; }
  void undo(){ auto [a,b]=hist.back(); hist.pop_back(); p[b]=b; s[a]-=s[b]; } };
static string encR(int r,int par,const vector<vector<int>>&A){ vector<string> c; for(int y:A[r]) if(y!=par) c.push_back(encR(y,r,A)); sort(c.begin(),c.end()); string s="("; for(auto&x:c) s+=x; return s+")"; }
struct Worker { UF uf; int pos[40]; unordered_set<string> keys; long lines=0;
  void leaf(){ lines++;
    // brackets: length d at [pos[d], pos[d]+d]
    vector<vector<int>> A(M); for(int d=1;d<M;d++){ A[pos[d]].push_back(pos[d]+d); A[pos[d]+d].push_back(pos[d]); }
    unsigned mark=0;
    for(int g=0; g<=M; g++){ int k=0; bool ok=true, stop=false;
      for(int d=M-1; d>=1; d--){ bool cr = pos[d]<g && g<=pos[d]+d; if(cr){ if(stop){ok=false;break;} k++; } else stop=true; }
      if(!ok) continue; int dd=M-k; if(dd<1) continue;
      int v1=g-dd; if(v1>=0) mark|=1u<<v1; int v2=g+dd-1; if(v2<=M-1 && g+dd<=M) mark|=1u<<v2; }
    for(int v=0; v<M; v++) if(mark>>v&1) keys.insert(encR(v,-1,A)); }
  void rec(int d){ if(d==0){ leaf(); return; }
    for(int a=0; a+d<=M-1; a++){ if(uf.un(a,a+d)){ pos[d]=a; rec(d-1); uf.undo(); } } }
};
int main(int argc,char**argv){ M=atoi(argv[1]); int TH= argc>2? atoi(argv[2]) : 4;
  // prefixes: lengths M-1 (pos 0), M-2 (pos 0, one of each mirror pair), then all choices for lengths M-3..M-1-DEP
  vector<vector<int>> pre; int DEP=min(M-2, 5);
  { UF u; u.init(M); vector<int> cur; int p[40];
    function<void(int)> go=[&](int d){ if(d==M-1-DEP || d==0){ vector<int> v; for(int e=M-1;e>d;e--) v.push_back(p[e]); pre.push_back(v); return; }
      for(int a=0;a+d<=M-1;a++){ if(d==M-1 && a!=0) continue; if(d==M-2 && a!=0) continue; if(u.un(a,a+d)){ p[d]=a; go(d-1); u.undo(); } } };
    if(M==2){ pre.push_back({0}); } else go(M-1); }
  atomic<size_t> nxt(0); vector<Worker> W(TH); vector<thread> T;
  for(int t=0;t<TH;t++) T.emplace_back([&,t]{ Worker&w=W[t]; while(true){ size_t i=nxt++; if(i>=pre.size()) break; w.uf.init(M);
      int d=M-1; bool ok=true; for(int a:pre[i]){ w.pos[d]=a; if(!w.uf.un(a,a+d)) ok=false; d--; } if(ok) w.rec(d); } });
  for(auto&t:T) t.join();
  unordered_set<string> all; long lines=0; for(auto&w:W){ lines+=w.lines; all.insert(w.keys.begin(),w.keys.end()); }
  char fn[64]; sprintf(fn,"t2keys_%d.txt",M); FILE*f=fopen(fn,"w"); vector<string> v(all.begin(),all.end()); sort(v.begin(),v.end()); for(auto&s:v) fprintf(f,"%s\n",s.c_str()); fclose(f);
  printf("M=%d graceful lines (one of each mirror pair) %ld, (tree, vertex orbit) keys with a T2 slot %zu\n",M,lines,all.size());
}
