// build.cpp N K SECONDS SEED MODE : the combined induction run as a builder, with no knowledge of a finished line.
// build(T, r on t, pin o at the outer end, pin i at the inner end): <= 7 nodes: exact.  Otherwise try a route:
//   peel: a leaf at an end (the pin, a leaf beside the pin, or any leaf if that end has no pin), build the smaller tree;
//   re-hang (only when the pin is stalled: not a leaf and no leaf beside it): one branch (at y) of the pin x is hung elsewhere
//   by an edge x'y' (at most 3 such steps in a row); once x is a leaf it is peeled; build that tree, then the branch may go back only if p(x)+p(y) = p(x')+p(y') in the line found.  Otherwise try again.
// MODE 1 = with re-hangs, 0 = peels only.  Requests are true (a line was found by the exact solver first).  Every line built is checked.
#include "../pair/core.h"
#include <functional>
#include <chrono>
typedef vector<vector<int>> Ad; static mt19937 g; static chrono::steady_clock::time_point dead; static long long tries=0,paid=0,unpaid=0; static int MODE=1; static bool late(){ return chrono::steady_clock::now()>dead; }
static mt19937 rq; // draws the requests, so that both modes get the same ones
static string rt(int n){ auto&g=rq; Ad ad(n); for(int v=1;v<n;v++){ int p; do p=g()%v; while(ad[p].size()>=3); ad[p].push_back(v); ad[v].push_back(p);} int r; do r=g()%n; while(ad[r].size()>2); function<string(int,int)> f=[&](int v,int p){ string s="("; for(int w:ad[v]) if(w!=p) s+=f(w,v); return s+")"; }; return f(r,-1); }
struct Q{ Ad ad; vector<int> nd; int r,t,o,i; }; // nd = living nodes
static Tree mk(const Q&q,vector<int>&id){ Tree T; id.assign(q.ad.size(),-1); vector<int> od={q.r}; id[q.r]=0; T.side={0}; T.par={-1}; for(size_t h=0;h<od.size();h++) for(int w:q.ad[od[h]]) if(id[w]<0){id[w]=od.size();od.push_back(w);T.side.push_back(!T.side[h]);T.par.push_back(h);} T.n=od.size(); T.ad.resize(T.n); for(int h=0;h<T.n;h++){for(int w:q.ad[od[h]])T.ad[h].push_back(id[w]); T.sz[T.side[h]]++;} return T; }
static void cutE(Ad&a,int u,int v){ a[u].erase(find(a[u].begin(),a[u].end(),v)); a[v].erase(find(a[v].begin(),a[v].end(),u)); }
static bool pins(const Q&q,const Tree&T,const vector<int>&id,vector<int>&pin){ pin.assign(T.n,-1); if(q.t<0||q.t>=T.f(0)) return false; pin[0]=q.t; auto put=[&](int v,int p){ int k=id[v]; if(pin[k]>=0&&pin[k]!=p) return false; for(int w=0;w<T.n;w++) if(w!=k&&T.side[w]==T.side[k]&&pin[w]==p) return false; pin[k]=p; return true; }; if(q.o>=0&&!put(q.o,0)) return false; if(q.i>=0&&!put(q.i,T.f(id[q.i])-1)) return false; return true; }
static bool build(const Q&q,vector<int>&pos,int R,int hang=0){ if(late()) return false; tries++; vector<int> id,pin; Tree T=mk(q,id); if(!pins(q,T,id,pin)||!Bal::ok(T,pin)) return false;
  if(T.n<=7){ Solver S(T,g()); S.rnd=true; if(S.solve(pin)!=1) return false; for(int v:q.nd) pos[v]=S.pos[id[v]]; return true; }
  for(int k=0;k<R&&!late();k++){ // choose an end
    bool outer=g()%2; int p=outer?q.o:q.i; vector<int> lf; if(p<0){ for(int v:q.nd) if(v!=q.r&&q.ad[v].size()==1) lf.push_back(v);} else { if(p!=q.r&&q.ad[p].size()==1) lf.push_back(p); for(int w:q.ad[p]) if(w!=q.r&&q.ad[w].size()==1) lf.push_back(w); }
    Q s=q; int x=-1,y=-1,x2=-1,y2=-1,z;
    if(!lf.empty()) { x=lf[g()%lf.size()]; z=q.ad[x][0]; }
    else { if(!MODE||hang>=3||p<0||p==q.r||q.ad[p].size()<2) continue; x=p; int c=g()%q.ad[x].size(); y=q.ad[x][c]; z=q.ad[x][c?0:1]; vector<char> in(q.ad.size(),0); vector<int> st={y}; in[y]=1; while(!st.empty()){int v=st.back();st.pop_back(); for(int w:q.ad[v]) if(!in[w]&&w!=x){in[w]=1;st.push_back(w);} }
      vector<pair<int,int>> C; for(int a:q.nd) if(!in[a]&&a!=x) for(int b:q.nd) if(in[b]&&T.side[id[a]]!=T.side[id[b]]&&q.ad[a].size()<3&&q.ad[b].size()<3&&!(b==y&&0)&&!(a==q.r&&q.ad[a].size()>1)&&!(b==q.r&&q.ad[b].size()>1)) C.push_back({a,b}); if(C.empty()) continue; auto e=C[g()%C.size()]; x2=e.first;y2=e.second; cutE(s.ad,x,y); s.ad[x2].push_back(y2); s.ad[y2].push_back(x2);
      if(s.ad[x].size()>1){ if(!build(s,pos,R,hang+1)) continue; if(pos[x]+pos[y]!=pos[x2]+pos[y2]){unpaid++;continue;} paid++; return true; } }
    cutE(s.ad,x,z); s.nd.erase(find(s.nd.begin(),s.nd.end(),x)); bool sr=T.side[id[x]]==0; if(outer&&sr) s.t--; (outer?s.o:s.i)=z; if(outer?s.i==x:s.o==x) continue; if(z==q.r&&s.t!=(outer?0:T.f(0)-1)) continue;
    if(!build(s,pos,R)) continue; int sx=T.side[id[x]]; if(outer){ for(int v:s.nd) if(T.side[id[v]]==sx) pos[v]++; pos[x]=0; } else pos[x]=T.sz[sx]-1;
    if(y>=0){ if(pos[x]+pos[y]!=pos[x2]+pos[y2]){unpaid++;continue;} paid++; } return true; }
  return false; }
int main(int c,char**v){ int n=atoi(v[1]),K=atoi(v[2]); double sec=atof(v[3]); g.seed(atoi(v[4])); rq.seed(atoi(v[4])+1000); MODE=atoi(v[5]); int ok=0,st=0,sk=0,tot=0; while(tot<K){ string nm=rt(n); Tree T=Tree::parse(nm); int u=1+rq()%(n-1),t=rq()%T.f(0); if(T.side[u]==0&&t==0) continue; vector<int> pin(n,-1); pin[u]=0; pin[0]=t; if(!Bal::ok(T,pin)) continue; Solver S(T,rq()); S.rnd=true; int a=-1; for(int k=0;k<10&&a<0;k++) a=S.solve(pin,300000); if(a!=1) continue; bool stall=T.ad[u].size()>1; for(int w:T.ad[u]) if(T.ad[w].size()==1&&w!=0) stall=false; tot++; st+=stall;
    Q q; q.ad=T.ad; for(int w=0;w<n;w++) q.nd.push_back(w); q.r=0;q.t=t;q.o=u;q.i=-1; dead=chrono::steady_clock::now()+chrono::microseconds((long long)(sec*1e6)); vector<int> pos(n,-1); bool b=false; while(!b&&!late()) b=build(q,pos,3); if(b){ Solver Z(T); Z.pos=pos; Z.check(); if(pos[u]!=0||pos[0]!=t){puts("WRONG PIN");return 1;} ok++; sk+=stall; } }
  printf("n=%d %s: true requests %d, built %d (%.0f%%); stalled ones built %d of %d; re-hangs that fitted back %lld, did not %lld (%.1f%% fit)\n",n,MODE?"peel + re-hang":"peel only     ",tot,ok,100.0*ok/tot,sk,st,paid,unpaid,100.0*paid/max(1LL,paid+unpaid)); }
