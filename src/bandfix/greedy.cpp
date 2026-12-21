// greedy.cpp: step 3. Search-free walks in C1 = {graceful lines} + {one down band lines} on big trees.
// One run per tree: start from an edge, then repeatedly insert one waiting vertex (its parent already placed) at a gap,
// keeping the line in the class; choose the move by a lexicographic score (letters of SCORE, in order):
//   G  result graceful (1) before band (0)
//   S  no stranded waiting vertex after the move (every waiting vertex has some legal insert)
//   C  number of legal (vertex, gap) inserts after the move
//   V  number of waiting vertices that have a graceful insert after the move
//   N  minus band width after the move (0 if graceful)
//   L  minus the doubled length D (band low) ; H plus the band position (prefer high bands)
//   P  vertex potential: prefer the vertex with the largest remaining subtree (unplaced descendants)
//   p  prefer the vertex with the smallest remaining subtree
//   R  random tiebreak (always applied last)
// With FINALBAND set, a run also counts as built if its last line has one band (a one-defect line of the whole tree).
// The run fails when no legal insert exists before all vertices are placed, or the last line is not graceful.
// CLASS letters as in walk.cpp: g graceful only; otherwise down bands, plus u (also up) U (up only) i (repair at once)
//   b (band at the bottom) w (width 1); 'd' alone = down bands, any.
// usage: ./greedy SCORE CLASS FAMILY N TREES SEED [STARTS]
//   FAMILY: rand (uniform, Pruefer), rrt (random recursive), cat (caterpillar), spider, tab (T(a,b,L)), lob (lobster)
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj; vector<int> par, sub; string SC, CL; mt19937 rng; bool has(char c){ return CL.find(c)!=string::npos; }
struct Move{ int w,g,cls,D,M; };
// line: vector of tree vertices by slot
void legal(const vector<int>& line, const vector<int>& pos, const vector<int>& waiting, vector<Move>& out, bool wasBand){
  int m=line.size(); out.clear();
  vector<pair<int,int>> E; for(int i=0;i<m;i++){ int v=line[i]; if(par[v]>=0 && pos[par[v]]>=0){ int a=min(i,pos[par[v]]), b=max(i,pos[par[v]]); E.push_back({a,b}); } }
  vector<int> cnt(m+2);
  int oD=-1,oM=-1; { vector<int> c0(m+1,0); for(auto&e:E) c0[e.second-e.first]++; for(int l=1;l<m;l++){ if(!c0[l]) oM=l; if(c0[l]>1) oD=l; } }
  for(int g=0; g<=m; g++){
    fill(cnt.begin(),cnt.end(),0); for(auto&e:E) cnt[e.second-e.first + (e.first<g && e.second>=g)]++;
    int miss0=0, mvs[3]={-1,-1,-1}, dv0=-1, dup=0; for(int l=1;l<=m;l++){ if(!cnt[l]){ if(miss0<3) mvs[miss0]=l; miss0++; } if(cnt[l]>1){dup+=cnt[l]-1; dv0=l;} }
    if(cnt[m+1]) continue; if(miss0>2||dup>1) continue;
    for(int w:waiting){ int p=pos[par[w]]; int pp=p+(p>=g); int e=abs(pp-g);
      int miss2, mv2=-1, dv2;
      if(!cnt[e]){ if(miss0==1){miss2=0;} else {miss2=1; mv2=(mvs[0]==e?mvs[1]:mvs[0]);} dv2=dv0; if(dup==0&&miss2==1) continue; }
      else { if(dup) continue; miss2=miss0; if(miss2!=1) continue; mv2=mvs[0]; dv2=e; }
      if(miss2==0){ if(wasBand && has('m') && e!=(oD<oM? oM+1 : oM)) continue; out.push_back({w,g,0,0,0}); continue; }
      if(has('g')) continue; if(has('i') && wasBand) continue;
      bool down=dv2<mv2; if(down && has('U')) continue; if(!down && !(has('u')||has('U'))) continue;
      if(has('b') && (down? dv2!=1 : mv2!=1)) continue; if(has('n') && !wasBand && dv2!=e) continue; if(has('w') && abs(mv2-dv2)!=1) continue;
      out.push_back({w,g,1,dv2,mv2}); }
  }
}
int reached=0;
int runTree(int u0,int v0,long& steps){
  // root at u0
  par.assign(n,-1); { vector<int> q={u0}; vector<char> vis(n,0); vis[u0]=1; for(size_t i=0;i<q.size();i++) for(int y:adj[q[i]]) if(!vis[y]){vis[y]=1;par[y]=q[i];q.push_back(y);} 
    sub.assign(n,1); for(int i=n-1;i>0;i--) sub[par[q[i]]]+=sub[q[i]]; }
  vector<int> line={u0,v0}; vector<int> pos(n,-1); pos[u0]=0; pos[v0]=1;
  bool band=false; vector<Move> mv, mv2; 
  auto waitingOf=[&](const vector<int>& pos){ vector<int> w; for(int x=0;x<n;x++) if(pos[x]<0 && pos[par[x]]>=0) w.push_back(x); return w; };
  while((int)line.size()<n){
    vector<int> W=waitingOf(pos); legal(line,pos,W,mv,band); steps++; reached=line.size();
    if(mv.empty()) return 0;
    if((int)line.size()==n-1){ for(auto&x:mv) if(x.cls==0) return 1; if(getenv("FINALBAND") && !mv.empty()) return 1; return 0; }
    // score each move
    vector<pair<vector<long>,int>> sc;
    for(int k=0;k<(int)mv.size();k++){ auto& x=mv[k]; vector<long> s;
      vector<int> L2=line; L2.insert(L2.begin()+x.g,x.w); vector<int> P2(n,-1); for(int i=0;i<(int)L2.size();i++) P2[L2[i]]=i;
      bool needEval = SC.find_first_of("SCV2")!=string::npos; vector<int> W2; long nl=0, strand=0, gv=0;
      if(needEval){ W2=waitingOf(P2); legal(L2,P2,W2,mv2,x.cls==1); nl=mv2.size(); set<int> has, hasg; for(auto&y:mv2){has.insert(y.w); if(y.cls==0) hasg.insert(y.w);} strand=W2.size()-has.size(); gv=hasg.size(); }
      long best2s=-1000000, best2c=-1;
      if(SC.find('2')!=string::npos && (int)L2.size()<n){ vector<Move> mv3; for(auto&y:mv2){ vector<int> L3=L2; L3.insert(L3.begin()+y.g,y.w); vector<int> P3(n,-1); for(int i=0;i<(int)L3.size();i++) P3[L3[i]]=i;
          if((int)L3.size()==n){ if(y.cls==0){best2s=0; best2c=1000000;} continue; }
          vector<int> W3=waitingOf(P3); legal(L3,P3,W3,mv3,y.cls==1); set<int> h; for(auto&z:mv3) h.insert(z.w); long st=-(long)(W3.size()-h.size()); long cc=mv3.size();
          if(st>best2s || (st==best2s && cc>best2c)){best2s=st; best2c=cc;} } }
      for(char c:SC){ switch(c){ case '2': s.push_back(best2s); s.push_back(best2c); break; case 'G': s.push_back(x.cls==0); break; case 'S': s.push_back(-strand); break; case 'C': s.push_back(nl); break; case 'V': s.push_back(gv); break;
        case 'N': s.push_back(x.cls?-(x.M-x.D):0); break; case 'L': s.push_back(x.cls?-x.D:0); break; case 'H': s.push_back(x.cls?x.D:0); break;
        case 'P': s.push_back(sub[x.w]); break; case 'p': s.push_back(-sub[x.w]); break; } }
      s.push_back(rng()%1000000); sc.push_back({s,k}); }
    auto best=max_element(sc.begin(),sc.end()); auto& x=mv[best->second];
    if(getenv("CHK")){ vector<int> L2=line; L2.insert(L2.begin()+x.g,x.w); int m2=L2.size(); vector<int> P2(n,-1); for(int i=0;i<m2;i++) P2[L2[i]]=i; vector<int> c(m2+1,0); for(int i=0;i<m2;i++){int v=L2[i]; if(par[v]>=0&&P2[par[v]]>=0) c[abs(i-P2[par[v]])]++;} int miss=0; for(int l=1;l<m2;l++) if(!c[l]) miss++; if((miss==0)!=(x.cls==0) || miss>1) fprintf(stderr,"BUG\n"); }
    line.insert(line.begin()+x.g,x.w); for(int i=0;i<(int)line.size();i++) pos[line[i]]=i; band = x.cls==1;
  }
  return 1;
}
void addE(int a,int b){ adj[a].push_back(b); adj[b].push_back(a); }
void genTree(const string& fam, mt19937& tr){
  adj.assign(n,{});
  if(fam=="rand"){ if(n==2){addE(0,1);return;} vector<int> pr(n-2); for(auto&x:pr) x=tr()%n; vector<int> deg(n,1); for(int x:pr) deg[x]++;
    for(int x:pr){ for(int j=0;j<n;j++) if(deg[j]==1){ addE(j,x); deg[j]--; deg[x]--; break; } }
    int a=-1,b=-1; for(int j=0;j<n;j++) if(deg[j]==1){ if(a<0)a=j; else b=j; } addE(a,b); return; }
  if(fam=="rrt"){ for(int v=1;v<n;v++) addE(tr()%v,v); return; }
  if(fam=="cat"){ int s=2+tr()%(n/2); for(int i=1;i<s;i++) addE(i-1,i); for(int v=s;v<n;v++) addE(tr()%s,v); return; }
  if(fam=="spider"){ int k=3+tr()%max(1,n/6); vector<int> last(k,0); int v=1; for(int i=0;i<k&&v<n;i++){ addE(0,v); last[i]=v; v++; } while(v<n){ int i=tr()%k; addE(last[i],v); last[i]=v; v++; } return; }
  if(fam=="tab"){ // D(a,b): A=0, w=1, B=2, path of L edges on w; a+b+L+3 = n
    int L=tr()%(n-3); int rest=n-3-L; int a=tr()%(rest+1), b=rest-a; addE(0,1); addE(1,2); int v=3; for(int i=0;i<a;i++) addE(0,v++); for(int i=0;i<b;i++) addE(2,v++); int last=1; for(int i=0;i<L;i++){ addE(last,v); last=v; v++; } return; }
  if(fam=="lob"){ int s=2+tr()%(n/3); for(int i=1;i<s;i++) addE(i-1,i); int v=s; while(v<n){ int at=tr()%s; addE(at,v); v++; if(v<n && tr()%2){ addE(v-1,v); v++; } } return; }
  fprintf(stderr,"bad family\n"); exit(1);
}
int main(int argc,char**argv){
  SC=argv[1]; CL=argv[2]; string fam=argv[3]; n=atoi(argv[4]); int T=atoi(argv[5]); int seed=atoi(argv[6]); int S=argc>7?atoi(argv[7]):1;
  mt19937 tr(seed); int built=0; long steps=0; long shortsum=0;
  for(int t=0;t<T;t++){ genTree(fam,tr); bool ok=false;
    for(int s=0;s<S&&!ok;s++){ int u=tr()%n; int v=adj[u][tr()%adj[u].size()]; rng.seed(seed*7919+t*31+s); ok=runTree(u,v,steps); }
    built+=ok; if(!ok) shortsum+=n-reached; }
  printf("score %s class %s family %s n=%d trees %d starts %d built %d mean_short %.1f\n",SC.c_str(),CL.c_str(),fam.c_str(),n,T,S,built, T>built? (double)shortsum/(T-built):0.0);
}
