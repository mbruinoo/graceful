// chainlast.cpp: chain form of the last-leaf statement for one tree, plus the line form for comparison.
// For every leaf x of T: (line) some graceful line of T from which x peels alone (T1);
// (chain T2) some line reachable from one edge by T2 + N whose last move is the T2 insert of x;
// (chain N) ... whose last move is an N move with x as one of its two leaves; the partners y are listed
// (tree distance, whether y is a farthest leaf from x, whether {x,y} is a diametral pair, siblings or not).
// Reachability as in src/pairrule/target.cpp (same reverse moves).
// usage: ./chainlast "EDGES"      (vertices 0..n-1, n <= 16)
#include <bits/stdc++.h>
using namespace std;
int n; vector<pair<int,int>> TE; vector<vector<int>> TA;
unordered_map<string,int> memo;
string keyOf(const vector<int>&lab){ int m=0; for(int x:lab) if(x>=0) m++; string a,b; for(int x:lab){ a+=char(x<0?'.':'a'+x); b+=char(x<0?'.':'a'+(m-1-x)); } return min(a,b); }
bool gracefulLab(const vector<int>&lab,int m){ vector<int> c(m+1,0); for(auto&e:TE){ if(lab[e.first]<0||lab[e.second]<0) continue; int L=abs(lab[e.first]-lab[e.second]); if(L<1||L>=m||c[L]) return false; c[L]=1; } return true; }
int countPresent(const vector<int>&lab){ int m=0; for(int x:lab) if(x>=0) m++; return m; }
bool isLeafIn(const vector<int>&lab,int v){ int d=0; for(int y:TA[v]) if(lab[y]>=0) d++; return d==1; }
vector<int> peel(const vector<int>&lab,int v){ vector<int> r=lab; int s=lab[v]; r[v]=-1; for(auto&x:r) if(x>s) x--; return r; }
// is (l1 then l2) a reverse N move from lab? returns r2 (the line before the move) or empty
vector<int> revN(const vector<int>&lab,int l1,int l2){ int m=countPresent(lab);
  if(lab[l2]<0||!isLeafIn(lab,l2)) return {}; auto r1=peel(lab,l2); if(r1[l1]<0||!isLeafIn(r1,l1)) return {};
  auto r2=peel(r1,l1); if(!gracefulLab(r2,m-2)) return {};
  int p1=-1; for(int y:TA[l1]) if(r1[y]>=0) p1=y; int p2=-1; for(int y:TA[l2]) if(lab[y]>=0) p2=y;
  int g1=r1[l1], g2=lab[l2]; int mm=m-2; int k=0;
  for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b) k++; }
  int D=mm-1-k; if(D<1 || abs(r1[p1]-g1)!=D) return {};
  for(auto&e:TE){ if(r2[e.first]<0||r2[e.second]<0) continue; int a=min(r2[e.first],r2[e.second]), b=max(r2[e.first],r2[e.second]); if(a<g1 && g1<=b && b-a < mm-k) return {}; }
  if(abs(lab[p2]-g2)!=D+2) return {}; return r2; }
bool reach(const vector<int>&lab){ int m=countPresent(lab); if(m==2) return true;
  string key=keyOf(lab); auto it=memo.find(key); if(it!=memo.end()) return it->second;
  bool ok=false;
  for(int v=0;v<n && !ok;v++) if(lab[v]>=0 && isLeafIn(lab,v)){ auto r=peel(lab,v); if(gracefulLab(r,m-1) && reach(r)) ok=true; }
  for(int l2=0;l2<n && !ok;l2++) for(int l1=0;l1<n && !ok;l1++) if(l1!=l2){ auto r2=revN(lab,l1,l2); if(!r2.empty() && reach(r2)) ok=true; }
  memo[key]=ok; return ok; }
int main(int argc,char**argv){
  string s=argv[1]; for(char&c:s) if(c=='-'||c==',') c=' '; stringstream ss(s); int a,b; n=0; while(ss>>a>>b){ TE.push_back({a,b}); n=max(n,max(a,b)+1); }
  TA.assign(n,{}); for(auto&e:TE){ TA[e.first].push_back(e.second); TA[e.second].push_back(e.first); }
  vector<vector<int>> labs; vector<int> lab(n,-1), used(n,0), lenUsed(n,0);
  vector<int> order; { vector<int> vis(n,0); int root=0; for(int v=0;v<n;v++) if(TA[v].size()>TA[root].size()) root=v; order.push_back(root); vis[root]=1; for(size_t i=0;i<order.size();i++) for(int y:TA[order[i]]) if(!vis[y]){vis[y]=1; order.push_back(y);} }
  function<void(int)> rec=[&](int i){ if(i==n){ vector<int> mir(n); for(int v=0;v<n;v++) mir[v]=n-1-lab[v]; if(lab<=mir) labs.push_back(lab); return; }
    int v=order[i]; int par=-1; for(int y:TA[v]) if(lab[y]>=0) par=y;
    for(int x=0;x<n;x++) if(!used[x]){ if(par>=0){ int L=abs(x-lab[par]); if(L==0||lenUsed[L]) continue; lenUsed[L]=1; } used[x]=1; lab[v]=x; rec(i+1); lab[v]=-1; used[x]=0; if(par>=0) lenUsed[abs(x-lab[par])]=0; } };
  rec(0);
  vector<vector<int>> dist(n,vector<int>(n,-1)); for(int s0=0;s0<n;s0++){ dist[s0][s0]=0; vector<int> q={s0}; for(size_t i=0;i<q.size();i++) for(int y:TA[q[i]]) if(dist[s0][y]<0){dist[s0][y]=dist[s0][q[i]]+1; q.push_back(y);} }
  int diam=0; for(auto&r:dist) for(int d:r) diam=max(diam,d);
  vector<int> leaves; for(int v=0;v<n;v++) if(TA[v].size()==1) leaves.push_back(v);
  int nreach=0; map<int,int> lineOK, chainT2; map<int,map<int,int>> chainN; map<int,map<int,int>> lineT4;
  for(auto&L:labs){ bool r=reach(L); if(r) nreach++;
    for(int x:leaves){ auto p=peel(L,x); bool single=gracefulLab(p,n-1); if(single){ lineOK[x]++; if(reach(p)) chainT2[x]++; }
      for(int y:leaves) if(y!=x){ auto r2=revN(L,x,y); auto r3=revN(L,y,x); if((!r2.empty()&&reach(r2))||(!r3.empty()&&reach(r3))) chainN[x][y]++; } } }
  if(getenv("PRINTX")){ int X=atoi(getenv("PRINTX")); set<string> out;
    for(auto&L:labs){ for(int y:leaves) if(y!=X){ for(int o=0;o<2;o++){ auto r2= o? revN(L,y,X) : revN(L,X,y); if(r2.empty()||!reach(r2)) continue;
          // describe: slots of the non-leaf vertices, then sorted slot sets of the leaves of each vertex
          string d; for(int v=0;v<n;v++) if(TA[v].size()>1 || v==X){ d+=" "+to_string(v)+":"+to_string(L[v]); }
          for(int v=0;v<n;v++){ vector<int> ls; for(int z:TA[v]) if(TA[z].size()==1 && z!=X) ls.push_back(L[z]); if(ls.size()>1){ sort(ls.begin(),ls.end()); d+=" leaves("+to_string(v)+"):"; for(int t:ls) d+=to_string(t)+","; } }
          d+= string("  N with partner on ")+to_string(TA[y][0])+(o?" (partner first)":" (x first)"); out.insert(d); } } }
    for(auto&d:out) printf("FINAL%s\n",d.c_str()); }
  printf("tree n=%d diameter %d graceful lines (up to mirror) %zu reachable %d\n",n,diam,labs.size(),nreach);
  for(int x:leaves){ int far=0; for(int y:leaves) far=max(far,dist[x][y]);
    printf(" leaf %d (parent %d, deg %zu): lines with x peeling alone %d, of them reachable after the peel %d",x,TA[x][0],TA[TA[x][0]].size(),lineOK[x],chainT2[x]);
    if(!chainT2[x]){ printf(" | N partners:"); for(auto&p:chainN[x]){ int y=p.first; printf(" %d(d%d%s%s%s)x%d",y,dist[x][y],dist[x][y]==far?",farthest":"",dist[x][y]==diam?",diametral":"",TA[x][0]==TA[y][0]?",sib":"",p.second);} }
    printf("\n"); }
}
