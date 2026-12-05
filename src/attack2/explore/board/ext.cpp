// Leaf extension by local surgery.  Usage: ext N [verbose]
// For every tree T on N vertices and every vertex v (up to automorphism), ask whether some
// growth placement P of T (labels 0..m, m=N-1) yields a growth placement of T+leaf(v) on
// labels 0..m+1 by one of these surgeries (result checked: growth placement AND tree
// isomorphic to T+leaf at v):
//  S1 end      : Lemma 6.  p(v)=0: add leaf m+1 on v.  p(v)=m: shift all labels up, leaf 0 on v.
//  S2 gap      : Lemma 8.  open a gap at g (labels >= g move up by one), leaf at g joined to v.
//  S3 gap+swap : S2, then exchange the labels of the new leaf and one other vertex w.
//  S4 gap+flip : S2, then reverse one label interval [a,b] (x -> a+b-x on it).
//  S5 flip+end : reverse one label interval [a,b] of P (no gap), then apply S1 if it is
//                still a growth placement with v at an end  [interval flip then Lemma 6].
// Prints counts of (T,v) orbits not covered by each surgery and the smallest examples.
#include <bits/stdc++.h>
using namespace std;
int N, m;
typedef vector<pair<int,int>> Edges;   // edges as label pairs
string encR(const vector<vector<int>>&adj,int v,int pa){ vector<string> ch; for(int u:adj[v]) if(u!=pa) ch.push_back(encR(adj,u,v)); sort(ch.begin(),ch.end()); string s="("; for(auto&c:ch) s+=c; return s+")"; }
string canonU(const Edges&E,int nv){
  vector<vector<int>> adj(nv); for(auto&e:E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
  vector<int> deg(nv), layer; int rem=nv; vector<char> gone(nv,0);
  for(int i=0;i<nv;i++){ deg[i]=adj[i].size(); if(deg[i]<=1) layer.push_back(i);}
  while(rem>2){ vector<int> nx; for(int v:layer){ gone[v]=1; rem--; for(int u:adj[v]) if(!gone[u]&&--deg[u]==1) nx.push_back(u);} layer=nx; }
  if(layer.size()==1) return encR(adj,layer[0],-1);
  string a=encR(adj,layer[0],layer[1]), b=encR(adj,layer[1],layer[0]); if(a>b) swap(a,b); return a+"|"+b;
}
string canonRooted(const Edges&E,int nv,int r){ vector<vector<int>> adj(nv); for(auto&e:E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);} return encR(adj,r,-1); }
// growth test on labels 0..M with M edges
bool isGrowth(const Edges&E,int M){
  vector<int> lo(M+1,-1);
  for(auto&e:E){ int L=abs(e.first-e.second); if(L<1||L>M||lo[L]!=-1) return false; lo[L]=min(e.first,e.second); }
  vector<char> used(M+1,0);
  if(lo[M]!=0) return false; used[0]=used[M]=1;
  for(int L=M-1;L>=1;L--){ int a=lo[L], b=a+L; if(used[a]==used[b]) return false; used[a]=used[b]=1; }
  return true;
}
// enumerate growth placements on 0..m
vector<Edges> allP; int pp[40];
void gen(int k, unsigned used){
  if(k==0){ Edges E; for(int L=1;L<=m;L++) E.push_back({pp[L],pp[L]+L}); allP.push_back(E); return; }
  for(int q=0;q+k<=m;q++){ bool a=used>>q&1, b=used>>(q+k)&1; if(a==b) continue; pp[k]=q; gen(k-1, used|1u<<q|1u<<(q+k)); }
}
int main(int argc,char**argv){
  N=atoi(argv[1]); m=N-1; int verbose=argc>2?atoi(argv[2]):0;
  pp[m]=0; gen(m-1, 1u|1u<<m);
  map<string,vector<int>> byT; for(size_t i=0;i<allP.size();i++) byT[canonU(allP[i],N)].push_back(i);
  vector<vector<string>> RC(allP.size());
  auto rc=[&](int pi,int v)->const string&{ if(RC[pi].empty()){ for(int u=0;u<N;u++) RC[pi].push_back(canonRooted(allP[pi],N,u)); } return RC[pi][v]; };
  const char* NAMES[6]={"","S1 end","S2 gap","S3 gap+swap","S4 gap+flip","S5 gap+transp"};
  long orbits=0; long fail[6]={0}; long failAll=0; vector<vector<string>> ex(6);
  long hitcount[6]={0};
  for(auto&tc:byT){
    const Edges&E0=allP[tc.second[0]];
    // orbits of vertices: rooted canon in the first placement (labels = vertices)
    map<string,int> orb; for(int v=0;v<N;v++) orb.emplace(canonRooted(E0,N,v),v);
    for(auto&o:orb){
      orbits++;
      int v0=o.second; Edges Et=E0; Et.push_back({v0,N}); string target=canonU(Et,N+1);
      bool ok[6]={0}; string wit[6];
      auto show=[&](const Edges&P,int g,int vv,const Edges&R,string what){ string s="P:"; for(auto&e:P) s+=" "+to_string(e.first)+"-"+to_string(e.second); s+=" | v@"+to_string(vv)+" gap "+to_string(g)+" "+what+" -> "; vector<pair<int,int>> RR; for(auto&e:R) RR.push_back({abs(e.first-e.second),min(e.first,e.second)}); sort(RR.rbegin(),RR.rend()); for(auto&e:RR) s+=to_string(e.second)+"-"+to_string(e.second+e.first)+" "; return s; };
      auto test=[&](const Edges&E)->bool{ return isGrowth(E,m+1) && canonU(E,N+1)==target; };
      for(int pi:tc.second){
        const Edges&P=allP[pi];
        // vertices of P equivalent to v (same rooted canon) -- try all of them
        vector<int> vs; for(int v=0;v<N;v++) if(rc(pi,v)==o.first) vs.push_back(v);
        for(int v:vs){
          if(!ok[1]&&(v==0||v==m)) ok[1]=true;
          for(int g=0;g<=m+1;g++){
            Edges Q; for(auto&e:P) Q.push_back({e.first+(e.first>=g), e.second+(e.second>=g)}); int vv=v+(v>=g);
            Q.push_back({g,vv});
            if(!ok[2] && test(Q)) ok[2]=true;
            if(!ok[3]) for(int w=0;w<=m+1&&!ok[3];w++) if(w!=g){ Edges R=Q; for(auto&e:R){ auto f=[&](int x){return x==g?w:(x==w?g:x);}; e={f(e.first),f(e.second)}; } if(test(R)){ ok[3]=true; wit[3]=show(P,g,vv,R,"swap leaf<->"+to_string(w)); } }
            if(!ok[5]) for(int x=0;x<=m+1&&!ok[5];x++) for(int y=x+1;y<=m+1&&!ok[5];y++){ Edges R=Q; for(auto&e:R){ auto f=[&](int z){return z==x?y:(z==y?x:z);}; e={f(e.first),f(e.second)}; } if(test(R)){ ok[5]=true; wit[5]=show(P,g,vv,R,"transp "+to_string(x)+","+to_string(y)); } }
            if(!ok[4]) for(int a=0;a<=m+1&&!ok[4];a++) for(int b=a+1;b<=m+1&&!ok[4];b++){ Edges R=Q; for(auto&e:R){ auto f=[&](int x){return (x>=a&&x<=b)?a+b-x:x;}; e={f(e.first),f(e.second)}; } if(test(R)){ ok[4]=true; wit[4]=show(P,g,vv,R,"flip ["+to_string(a)+","+to_string(b)+"]"); } }
          }
        }
        if(ok[1]&&ok[2]&&ok[3]&&ok[4]&&ok[5]) break;
      }
      // S1 subset of S2 subset of S3,S4 ; S1 subset S5
      bool any=false; for(int s=1;s<=5;s++){ if(ok[s]){hitcount[s]++; any=true;} else { fail[s]++; if(ex[s].size()<6) ex[s].push_back(tc.first+"  v-rooted "+o.first+"  #P="+to_string(tc.second.size())); } }
      if(!any) failAll++;
      if(verbose && !ok[2]){ printf("  S2-hard: T=%s v=%s ok=%d%d%d%d%d\n",tc.first.c_str(),o.first.c_str(),ok[1],ok[2],ok[3],ok[4],ok[5]); for(int s=3;s<=5;s++) if(ok[s]) printf("     S%d %s\n",s,wit[s].c_str()); }
    }
  }
  printf("N=%d trees=%zu placements=%zu (T,v) orbits=%ld\n",N,byT.size(),allP.size(),orbits);
  for(int s=1;s<=5;s++){ printf(" %-12s fails on %ld orbits\n",NAMES[s],fail[s]); for(auto&x:ex[s]) printf("     %s\n",x.c_str()); }
  printf(" none of S1..S5: %ld\n",failAll);
}
