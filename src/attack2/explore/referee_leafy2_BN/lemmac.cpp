// Referee BN: independent check of Lemma C (conveyor) and of the swap step of Lemma E
// on every graceful placement of every tree with m edges (m+1 vertices).
// Placement: lab2v[label] = vertex id; edges as pairs of vertex ids.
#include <bits/stdc++.h>
using namespace std;
int M;
vector<pair<int,int>> E; // edges in labels, E[d-1] = (x, x+d)
int par[32];
int fnd(int x){return par[x]==x?x:fnd(par[x]);}
long long nplace=0, nfeed=0, nend=0, fail=0, r1feeds=0, r1rightIsNew=0, missingRecv=0, swapchk=0;
map<string,long long> failkind;

struct P { int m; vector<int> lab2v; vector<pair<int,int>> ed; }; // ed in vertex ids
// labels of a vertex
static vector<int> v2lab(const P&p){ vector<int> w(p.lab2v.size()); for(int l=0;l<(int)p.lab2v.size();l++) w[p.lab2v[l]]=l; return w;}
// crossing lengths of gap g (slot before label g): edges x<g<=y
static vector<int> crossing(const P&p,int g){ auto w=v2lab(p); vector<int> c; for(auto&e:p.ed){int x=w[e.first],y=w[e.second]; if(x>y) swap(x,y); if(x<g&&g<=y) c.push_back(y-x);} sort(c.begin(),c.end()); return c;}
static bool graceful(const P&p){ auto w=v2lab(p); vector<int> seen(p.m+2,0); for(auto&e:p.ed){int d=abs(w[e.first]-w[e.second]); if(d<1||d>p.m||seen[d]) return false; seen[d]=1;} return (int)p.ed.size()==p.m; }
// usable length of gap g, or -1
static int usable(const P&p,int g){ auto c=crossing(p,g); int r=p.m+1-(int)c.size(); for(int i=0;i<(int)c.size();i++) if(c[i]!=r+i) return -1; return r; }
// insert new vertex at gap g joined to vertex u (vertex id); new vertex id = lab2v.size()
static P insertAt(const P&p,int g,int u){ P q; q.m=p.m+1; int nv=p.lab2v.size(); q.lab2v=p.lab2v; q.lab2v.insert(q.lab2v.begin()+g,nv); q.ed=p.ed; q.ed.push_back({u,nv}); return q; }
static void bad(const string&k){ fail++; failkind[k]++; }

void process(){
  nplace++;
  P p; p.m=M; p.lab2v.resize(M+1); iota(p.lab2v.begin(),p.lab2v.end(),0); p.ed=E;
  int m=M;
  for(int g=1; g<=m; g++){
    int r=usable(p,g); if(r<0) continue;
    if(r<1||r>m) bad("r out of range interior");
    // left feed
    int a=g-r, b=g+r-1;
    if(a<0 && b>m) missingRecv++;
    for(int side=0; side<2; side++){
      int recvLab = side==0? a : b; if(recvLab<0||recvLab>m) continue;
      int u=p.lab2v[recvLab];
      P q=insertAt(p,g,u); nfeed++;
      if(!graceful(q)) { bad("feed not graceful"); continue; }
      int ng = side==0? g : g+1;
      int nr=usable(q,ng); if(nr!=r) { bad("new gap not usable with r"); continue; }
      int na=ng-r, nb=ng+r-1; // new receivers (labels in q)
      int newv=p.lab2v.size();
      if(side==0){
        // claim: left receiver is a (same vertex); right receiver = vertex at old label g+r-2 (if exists)
        if(q.lab2v[na]!=u) bad("left feed: left receiver changed");
        bool oldExists = (g+r-2>=0 && g+r-2<=m);
        bool newExists = (nb>=0 && nb<=q.m);
        if(r==1){ r1feeds++; if(newExists && q.lab2v[nb]==newv) r1rightIsNew++; }
        else {
          if(oldExists!=newExists) bad("left feed: right receiver existence");
          else if(newExists && q.lab2v[nb]!=p.lab2v[g+r-2]) bad("left feed: right receiver identity");
        }
      } else {
        if(q.lab2v[nb]!=u) bad("right feed: right receiver changed");
        bool oldExists = (g-r+1>=0 && g-r+1<=m);
        bool newExists = (na>=0 && na<=q.m);
        if(r==1){ r1feeds++; if(newExists && q.lab2v[na]==newv) r1rightIsNew++; }
        else {
          if(oldExists!=newExists) bad("right feed: left receiver existence");
          else if(newExists && q.lab2v[na]!=p.lab2v[g-r+1]) bad("right feed: left receiver identity");
        }
      }
      // Lemma E swap: feed then end insertion == end insertion then feed (same placement)
      for(int top=0; top<2; top++){
        // feed-then-end
        P q2 = top? insertAt(q,q.m+1,q.lab2v[0]) : insertAt(q,0,q.lab2v[q.m]);
        // end-then-feed
        P p1 = top? insertAt(p,p.m+1,p.lab2v[0]) : insertAt(p,0,p.lab2v[p.m]);
        int g1 = top? g : g+1;
        if(usable(p1,g1)!=r) { bad("swap: gap not usable after end"); continue; }
        int rl = side==0? g1-r : g1+r-1;
        if(rl<0||rl>p1.m||p1.lab2v[rl]!=u) { bad("swap: receiver moved"); continue; }
        // vertex ids: in q2 the feed vertex is newv=m+1 and end vertex m+2; in p1 end vertex is m+1. Rename.
        P q3=insertAt(p1,g1,u); // feed vertex id m+2 here
        vector<int> A=q2.lab2v, B=q3.lab2v;
        for(auto&x:B){ if(x==m+1) x=m+2; else if(x==m+2) x=m+1; }
        swapchk++;
        if(A!=B) bad("swap: placements differ");
      }
    }
    // end insertions keep gap g usable with same r and receivers
    for(int top=0; top<2; top++){
      P q = top? insertAt(p,m+1,p.lab2v[0]) : insertAt(p,0,p.lab2v[m]); nend++;
      if(!graceful(q)) { bad("end not graceful"); continue; }
      int ng = top? g : g+1;
      if(usable(q,ng)!=r) { bad("end: gap not usable with r"); continue; }
      int na=ng-r, nb=ng+r-1;
      bool ae=(a>=0), be=(b<=m), nae=(na>=0), nbe=(nb<=q.m);
      if(ae!=nae){ if(!ae && nae && q.lab2v[na]==(int)p.lab2v.size() && !top) failkind["  (end: missing left receiver becomes the new bottom point)"]++; bad("end: left existence");} else if(ae && q.lab2v[na]!=p.lab2v[a]) bad("end: left identity");
      if(be!=nbe){ if(!be && nbe && q.lab2v[nb]==(int)p.lab2v.size() && top) failkind["  (end: missing right receiver becomes the new top point)"]++; bad("end: right existence (receiver appears/disappears)");} else if(be && q.lab2v[nb]!=p.lab2v[b]) bad("end: right identity");
    }
  }
}
void rec(int d){
  if(d==0){ process(); return; }
  for(int x=0; x+d<=M; x++){
    int a=fnd(x), b=fnd(x+d); if(a==b) continue;
    // record and union (no path compression for easy undo)
    par[a]=b; E[d-1]={x,x+d}; rec(d-1); par[a]=a;
  }
}
int main(int argc,char**argv){
  int nmax=atoi(argv[1]);
  for(M=1; M<=nmax-1; M++){
    E.assign(M,{0,0}); for(int i=0;i<=M;i++) par[i]=i;
    long long f0=fail, p0=nplace, fe0=nfeed;
    rec(M);
    printf("n=%d vertices: placements %lld, feeds %lld, failures %lld\n", M+1, nplace-p0, nfeed-fe0, fail-f0);
    fflush(stdout);
  }
  printf("TOTAL placements %lld feeds %lld end-insertions %lld swap-checks %lld failures %lld\n",nplace,nfeed,nend,swapchk,fail);
  printf("r=1 feeds %lld, of which the 'other' new receiver is the new point: %lld\n", r1feeds, r1rightIsNew);
  printf("interior usable gaps with neither receiver existing: %lld\n", missingRecv);
  for(auto&k:failkind) printf("  FAIL %s : %lld\n", k.first.c_str(), k.second);
}
