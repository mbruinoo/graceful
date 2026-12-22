// Referee stair_A. A line is p[1..N]: bracket k sits on p[k], p[k]+k, slots 0..N. Written from the definitions only.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <random>
#include <cstring>
using namespace std;
typedef vector<int> V;
struct Bad{const char*why;}; struct Goal{};
#define NEED(c,w) do{ if(!(c)) throw Bad{w}; }while(0)
static long long JUMPS=0;
struct Line{
  int N; V p;
  // definition: N brackets on N+1 slots, one of each length (built in), inside the line, no loop => tree
  bool tree()const{ static thread_local int u[1024]; for(int i=0;i<=N;i++)u[i]=i;
    auto f=[&](int x){while(u[x]!=x){u[x]=u[u[x]];x=u[x];}return x;};
    for(int k=1;k<=N;k++){ if(p[k]<0||p[k]+k>N) return false; int a=f(p[k]),b=f(p[k]+k); if(a==b) return false; u[a]=b;} return true;}
  // slots cut off from slot `root` when bracket g is taken away
  void branch(int g,int root,vector<char>&in)const{ static thread_local int u[1024]; for(int i=0;i<=N;i++)u[i]=i;
    auto f=[&](int x){while(u[x]!=x){u[x]=u[u[x]];x=u[x];}return x;};
    for(int k=1;k<=N;k++) if(k!=g) u[f(p[k])]=f(p[k]+k);
    int r=f(root); in.assign(N+1,0); for(int i=0;i<=N;i++) in[i]=f(i)!=r; }
  void jump(int g,int q){ NEED(q!=p[g],"idle jump"); NEED(q>=0&&q+g<=N,"seat off the line"); p[g]=q; JUMPS++; NEED(tree(),"not a tree after jump"); }
  void mirror(){ for(int k=1;k<=N;k++) p[k]=N-p[k]-k; }
  // nested staircase for all brackets > lam
  bool stair(int lam)const{ if(p[N]!=0) return false; for(int k=N-1;k>lam;k--) if(p[k]!=p[k+1]&&p[k]!=p[k+1]+1) return false; return true;}
};
struct Round{ // one round: brackets > lam a staircase, bring lam into the staircase
  Line&x; int lam,s,t,R; bool wide,lit; mt19937*rng; long long pushes=0,trades=0; vector<char> in;
  Round(Line&x_,int l,bool lit_,mt19937*r=0):x(x_),lam(l),lit(lit_),rng(r){}
  void chk(){ if(wide) return; x.branch(lam,0,in); if(in[t]) throw Goal(); }
  void J(int g,int q){ x.jump(g,q); chk(); }
  V word(){ V w(lam); vector<char>u(lam+1,0); for(int k=1;k<=lam;k++){int v=x.p[k]-s; NEED(v>=0&&v<lam,"not a word"); NEED(!w[v],"not a word"); w[v]=k;} return w;}
  void push(){ bool any=true; while(any){ any=false; for(int g=1;g<=lam;g++){ x.branch(g,0,in); int u=t; while(!in[u]) u--; NEED(u>=s,"empty branch");
        if(u==x.p[g]) continue; NEED(u>x.p[g],"push moves left"); J(g,u); pushes++; any=true; } } word(); }
  // k at v, larger g at v+k  ->  g at v, k at v+k
  void fwd(int v,int k){ V w=word(); NEED(v>=0&&v+k<lam&&w[v]==k&&w[v+k]>k,"trade not set up"); int g=w[v+k]; J(g,s+v); J(k,s+v+k); trades++; }
  void bck(int v,int k){ V w=word(); NEED(v>=0&&v+k<lam&&w[v+k]==k&&w[v]>k,"trade back not set up"); int g=w[v]; J(k,s+v); J(g,s+v+k); trades++; }
  // Step 3 exactly as written: claim for k
  void literal(int k,const V&T){ if(k==0){ NEED(word()==T,"claim 0"); return; }
    V b; for(int c:T) if(c>=k) b.push_back(c); int want=find(b.begin(),b.end(),k)-b.begin();
    while(true){ V a; for(int c:word()) if(c>=k) a.push_back(c); int at=find(a.begin(),a.end(),k)-a.begin(); if(at==want){ NEED(a==b,"order above k differs"); break; }
      int lo=at<want?at:at-1; V M; for(int i=0;i<(int)a.size();i++){ M.push_back(a[i]); if(i==lo) for(int c=1;c<k;c++) M.push_back(c); }
      literal(k-1,M); if(at<want) fwd(lo,k); else bck(lo,k); }
    literal(k-1,T); }
  // the referee's short sort: carry the pair 1 2
  int pos(int c){ return x.p[c]-s; }
  void gather(){ while(pos(1)>pos(2)) bck(pos(1)-1,1); while(pos(1)<pos(2)-1) fwd(pos(1),1); }
  void right(){ int v=pos(1); fwd(v,1); fwd(v,2); }           // 1 2 g -> g 1 2
  void left(){ int v=pos(1)-1; bck(v,2); bck(v,1); }           // g 1 2 -> 1 2 g
  void exch(){ int v=pos(1); // 1 2 a b -> 1 2 b a
    fwd(v+1,2); fwd(v,1); fwd(v+1,1); bck(v+1,2); bck(v+1,1); bck(v,2); bck(v,1); }
  void quick(const V*T){ // to word T, or (T=0) to a word with lam at slot 0
    if(lam<3){ if(lam==2){ V w=word(); V tt=T?*T:V{2,1}; if(w!=tt){ if(w[0]==1) fwd(0,1); else bck(0,1);} } return; }
    gather();
    auto toward=[&](int b){ // bring b one place left past its left neighbour (neighbour not 1,2)
      while(pos(1)>pos(b)) left(); while(pos(2)==pos(b)-1) left(); while(pos(2)<pos(b)-2) right(); exch(); };
    if(!T){ while(true){ while(pos(1)<pos(lam)&&pos(2)==pos(lam)-1&&pos(1)==0){ right(); return; } if(pos(lam)==0) return; toward(lam);} }
    V r; for(int c:*T) if(c>2) r.push_back(c);
    for(int i=0;i<(int)r.size();i++) while(true){ V a; for(int c:word()) if(c>2) a.push_back(c); int at=find(a.begin(),a.end(),r[i])-a.begin(); if(at<=i) break; toward(r[i]); }
    // block to its place, then 2 and 1: 1 is free; place 2 by carrying the block, then 1
    int gap=0; for(int c:*T){ if(c==2) break; if(c>2) gap++; }
    while(pos(1)>gap) left(); while(pos(1)<gap) right();
    int w1=find(T->begin(),T->end(),1)-T->begin(); while(pos(1)>w1) bck(pos(1)-1,1); while(pos(1)<w1) fwd(pos(1),1);
    NEED(word()==*T,"quick sort wrong"); }
  // returns false when neither side has lam-1 slots
  bool run(){ int N=x.N; NEED(x.stair(lam),"outer not a staircase"); if(lam==N){ NEED(x.p[N]==0,"N"); return true; }
    s=x.p[lam+1]+1; t=s+lam-1; R=N-t; int L=s; NEED(L>=1&&R>=1,"margins"); bool mir=false;
    if(R<lam-1){ if(L<lam-1) return false; x.mirror(); mir=true; s=x.p[lam+1]+1; t=s+lam-1; swap(L,R); }
    wide=R>=lam; V outer(x.p.begin()+lam+1,x.p.end());
    try{ chk(); push();
      if(wide&&rng){ V T(lam); for(int i=0;i<lam;i++)T[i]=i+1; shuffle(T.begin(),T.end(),*rng); if(lit) literal(lam,T); else quick(&T); NEED(word()==T,"target word"); }
      if(lit){ V T=word(); T.erase(find(T.begin(),T.end(),lam)); T.insert(T.begin(),lam); literal(lam,T);} else quick(0);
      NEED(x.p[lam]==s,"lam not at slot 0"); }
    catch(Goal&){ NEED(!wide,"goal"); x.branch(lam,0,in); NEED(in[t],"goal false"); if(x.p[lam]!=t-lam) x.jump(lam,t-lam); }
    NEED(V(x.p.begin()+lam+1,x.p.end())==outer,"outer moved"); NEED(x.stair(lam-1),"lam not in the staircase");
    if(mir) x.mirror(); return true; }
};
// staircase -> star, one left slide at a time
static void tostar(Line&x){ while(true){ int k=0; for(int j=1;j<x.N;j++) if(x.p[j]!=x.p[j+1]){k=j;break;} if(!k) break; x.jump(k,x.p[k]-1); NEED(x.stair(0),"left the staircases"); } for(int k=1;k<=x.N;k++) NEED(x.p[k]==0,"not the star"); }
