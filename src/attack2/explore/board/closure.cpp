// Forward closure of leaf-extension surgeries, starting from the single edge.
// Usage: closure Nmax mode      mode 2 = S2 (clean gap, Lemma 8) only
//                               mode 3 = S2 + S3 (then swap the new leaf with one vertex)
//                               mode 5 = S2 + S5 (then exchange any two labels)
// A placement is a growth placement on labels 0..m stored as p[L] = lower foot of length L.
// Each step: for every reached placement, every vertex v, every gap g: new leaf at g joined to
// v (labels >= g move up), optionally followed by a transposition; keep growth placements.
// Prints per N: reached placements (of G(N)), reached trees (of all trees).
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> Edges;
string encR(const vector<vector<int>>&adj,int v,int pa){ vector<string> ch; for(int u:adj[v]) if(u!=pa) ch.push_back(encR(adj,u,v)); sort(ch.begin(),ch.end()); string s="("; for(auto&c:ch) s+=c; return s+")"; }
string canonU(const Edges&E,int nv){
  vector<vector<int>> adj(nv); for(auto&e:E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
  vector<int> deg(nv), layer; int rem=nv; vector<char> gone(nv,0);
  for(int i=0;i<nv;i++){ deg[i]=adj[i].size(); if(deg[i]<=1) layer.push_back(i);}
  while(rem>2){ vector<int> nx; for(int v:layer){ gone[v]=1; rem--; for(int u:adj[v]) if(!gone[u]&&--deg[u]==1) nx.push_back(u);} layer=nx; }
  if(layer.size()==1) return encR(adj,layer[0],-1);
  string a=encR(adj,layer[0],layer[1]), b=encR(adj,layer[1],layer[0]); if(a>b) swap(a,b); return a+"|"+b;
}
// growth test; returns key (lower feet by length) or empty
bool growthKey(const Edges&E,int M,string&key){
  int lo[40]; for(int L=0;L<=M;L++) lo[L]=-1;
  for(auto&e:E){ int L=abs(e.first-e.second); if(L<1||L>M||lo[L]!=-1) return false; lo[L]=min(e.first,e.second); }
  if(lo[M]!=0) return false; unsigned used=1u|1u<<M;
  for(int L=M-1;L>=1;L--){ int a=lo[L], b=a+L; if(((used>>a)&1)==((used>>b)&1)) return false; used|=1u<<a|1u<<b; }
  key.assign(M,0); for(int L=1;L<=M;L++) key[L-1]=char(lo[L]); return true;
}
int main(int argc,char**argv){
  int Nmax=atoi(argv[1]), mode=atoi(argv[2]);
  static const long long GN[]={0,0,1,2,4,12,32,116,412,1764,7888,40220,214600,1275368,7926160};
  static const long long TN[]={0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159};
  set<string> cur; cur.insert(string(1,char(0))); // N=2: edge 0-1
  for(int N=2;N<Nmax;N++){
    int m=N-1, M=m+1; set<string> nxt;
    for(auto&k:cur){
      Edges P; for(int L=1;L<=m;L++) P.push_back({k[L-1],k[L-1]+L});
      for(int v=0;v<=m;v++) for(int g=0;g<=M;g++){
        Edges Q; for(auto&e:P) Q.push_back({e.first+(e.first>=g), e.second+(e.second>=g)}); Q.push_back({g,v+(v>=g)});
        string key; if(growthKey(Q,M,key)) nxt.insert(key);
        if(mode==3){ for(int w=0;w<=M;w++) if(w!=g){ Edges R=Q; for(auto&e:R){ auto f=[&](int x){return x==g?w:(x==w?g:x);}; e={f(e.first),f(e.second)}; } if(growthKey(R,M,key)) nxt.insert(key);} }
        if(mode==5){ for(int x=0;x<=M;x++) for(int y=x+1;y<=M;y++){ Edges R=Q; for(auto&e:R){ auto f=[&](int z){return z==x?y:(z==y?x:z);}; e={f(e.first),f(e.second)}; } if(growthKey(R,M,key)) nxt.insert(key);} }
      }
    }
    cur.swap(nxt);
    set<string> trees; for(auto&k:cur){ Edges E; for(int L=1;L<=M;L++) E.push_back({k[L-1],k[L-1]+L}); trees.insert(canonU(E,N+1)); }
    if(getenv("DUMP")&&N+1==Nmax) for(auto&t:trees) fprintf(stderr,"%s\n",t.c_str());
    printf("mode %d N=%d placements %zu/%lld trees %zu/%lld\n",mode,N+1,cur.size(),GN[N+1],trees.size(),TN[N+1]); fflush(stdout);
  }
}
