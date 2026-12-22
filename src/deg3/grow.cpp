// grow.cpp : leaf-insert builder.  Reads lines "name t" (branch, target slot of the root).  Starting from the root
// alone, it puts in one node at a time, always a leaf of the part already built, always at a port of its parent:
// a place k on the new node's side such that the edges whose end on that side lies before k are exactly the
// D(k) longest ones, and the parent sits at place D(k) - k of the other side.  Then the new edge has sum D(k)
// and the line keeps its gap.  Randomised depth-first search with restarts; the finished line is checked from
// the definition.  Output: name t found(0/1) tries steps [places]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int n,F,G; vector<int> par,col,dep; vector<vector<int>> ad;
mt19937_64 rng(12345);
struct St{ int pos[256]; bool in[256]; int cnt[2]; int m; };
long long steps,LIM; int T; int fside; // fside = number of nodes on the root's side in the whole tree
int remainRoot(const St&s){ return fside - s.cnt[col[0]]; }
bool check(const St&s){ // all nodes in, places a permutation per side, sums 0..n-2
  vector<int> seen(2*n,0); for(int c=0;c<2;c++){vector<int> p; for(int v=0;v<n;v++) if(col[v]==c) p.push_back(s.pos[v]); sort(p.begin(),p.end()); for(int i=0;i<(int)p.size();i++) if(p[i]!=i) return false;}
  for(int v=1;v<n;v++){int a=v,b=par[v]; int i=col[a]==0? s.pos[a]:s.pos[b], j=col[a]==0? s.pos[b]:s.pos[a]; if(seen[i+j]++) return false;} return true; }
// ports for inserting a node on side X: list of (k, node at other side place D-k)
void ports(const St&s,int X,vector<pair<int,int>>&out){
  out.clear(); int fx=s.cnt[X], gy=s.cnt[1-X];
  // per place on X: its edges' sums
  static int mx[256],dg[256]; for(int i=0;i<fx;i++){mx[i]=-1;dg[i]=0;}
  static int atY[256]; for(int j=0;j<gy;j++) atY[j]=-1;
  for(int v=0;v<n;v++) if(s.in[v]){ if(col[v]!=X) atY[s.pos[v]]=v; }
  for(int v=1;v<n;v++) if(s.in[v]&&s.in[par[v]]){ int a=v,b=par[v]; int xa= col[a]==X? a:b, yb= col[a]==X? b:a; int sm=s.pos[xa]+s.pos[yb]; int i=s.pos[xa]; dg[i]++; mx[i]=max(mx[i],sm);}
  int D=0,M=-1; for(int k=0;k<=fx;k++){ if(k>0){D+=dg[k-1]; M=max(M,mx[k-1]);} if(M<D){ int j=D-k; if(j>=0&&j<gy&&atY[j]>=0) out.push_back({k,atY[j]}); } }
}
St best; bool found;
bool rec(St&s){
  if(found) return true; if(++steps>LIM) return false;
  if(s.m==n){ if(s.pos[0]==T && check(s)){best=s;found=true;return true;} return false; }
  // root steering
  int r=s.pos[0], R=remainRoot(s); if(r>T || r+R<T) return false;
  // options: frontier nodes v (parent in, v out), at ports of parent on col(v)
  vector<pair<int,int>> pt[2]; ports(s,0,pt[0]); ports(s,1,pt[1]);
  vector<pair<int,int>> opt; // (v,k)
  for(int X=0;X<2;X++) for(auto&q:pt[X]){ int u=q.second; for(int w:ad[u]) if(!s.in[w] && col[w]==X) { // take one leaf-twin only
        opt.push_back({w,q.first}); } }
  if(opt.empty()) return false;
  // random order; prefer nodes of large remaining subtree? plain random
  shuffle(opt.begin(),opt.end(),rng);
  // deduplicate identical (v,k)
  for(auto&o:opt){ int v=o.first,k=o.second,X=col[v]; St t=s; for(int w=0;w<n;w++) if(t.in[w]&&col[w]==X&&t.pos[w]>=k) t.pos[w]++; t.pos[v]=k; t.in[v]=1; t.cnt[X]++; t.m++;
    if(rec(t)) return true; if(steps>LIM) return false; }
  return false;
}
int main(int argc,char**argv){ LIM= argc>1? atoll(argv[1]):200000; int tries= argc>2? atoi(argv[2]):20; char buf[8192];
  while(scanf("%s %d",buf,&T)==2){ string nm=buf; par.clear();dep.clear(); vector<int> st; n=0;
    for(char ch:nm){ if(ch=='('){ int v=n++; par.push_back(st.empty()?-1:st.back()); dep.push_back(st.size()); st.push_back(v);} else st.pop_back(); }
    ad.assign(n,{}); for(int v=1;v<n;v++){ad[v].push_back(par[v]);ad[par[v]].push_back(v);} col.resize(n); fside=0; for(int v=0;v<n;v++){col[v]=dep[v]&1; if(!col[v]) fside++;}
    found=false; long long tot=0; int tr;
    for(tr=0;tr<tries&&!found;tr++){ rng.seed(1000*tr+7); St s; memset(&s,0,sizeof s); s.in[0]=1; s.pos[0]=0; s.cnt[0]=1; s.m=1; steps=0; rec(s); tot+=steps; }
    printf("%s %d %d %d %lld",nm.c_str(),T,found?1:0,tr,tot); if(found){printf(" [");for(int v=0;v<n;v++)printf("%d%s",best.pos[v],v+1<n?",":"");printf("]");} puts(""); fflush(stdout);
  }
}
