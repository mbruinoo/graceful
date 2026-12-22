// Referee B: section 2 of src/stairstep/WRITEUP.md carried out jump by jump, from the definitions only.
// A line: p[k] = left foot of the bracket of length k, k = 1..N, slots 0..N.  Every single jump is re-tested on the WHOLE line:
// one bracket changes, both feet on 0..N, and a breadth-first walk from slot 0 reaches every slot (N brackets + connected = tree).
//   ./sec2 all n        every eligible line on n nodes (lambda <= (N+4)/3), taken all the way to the star
//   ./sec2 box l        part (a): every inner tree with R = l, L = 0..1, joined to one fixed word; part (b): R = l-1, L = 1
//   ./sec2 rand n cnt seed   random eligible lines on n nodes, to the star
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> V;
struct Bad{string s;};
static ll jumps=0,maxj=0,trades=0;
struct Line{ int N; V p; ll cnt=0;
  bool tree()const{ vector<V> a(N+1); for(int k=1;k<=N;k++){ if(p[k]<0||p[k]+k>N) return false; a[p[k]].push_back(p[k]+k); a[p[k]+k].push_back(p[k]); }
    vector<char> s(N+1,0); V q{0}; s[0]=1; for(size_t i=0;i<q.size();i++) for(int y:a[q[i]]) if(!s[y]){s[y]=1;q.push_back(y);} return (int)q.size()==N+1; }
  void jump(int k,int x){ if(p[k]==x) return; p[k]=x; cnt++; jumps++; if(!tree()) throw Bad{"jump leaves the trees"}; }
  void mirror(){ for(int k=1;k<=N;k++) p[k]=N-k-p[k]; }
  // slots on the side of the bracket g that does not hold slot `out`
  vector<char> branch(int g,int out)const{ vector<V> a(N+1); for(int k=1;k<=N;k++) if(k!=g){ a[p[k]].push_back(p[k]+k); a[p[k]+k].push_back(p[k]); }
    vector<char> s(N+1,0); V q{out}; s[out]=1; for(size_t i=0;i<q.size();i++) for(int y:a[q[i]]) if(!s[y]){s[y]=1;q.push_back(y);} for(auto&c:s) c=!c; return s; }
};
struct Goal{};
// M = slots s .. s+lam-1; everything else is outer.  room = slots to the right of M.
struct Sorter{ Line&T; int s,lam; bool stop; V f; // f[v] length owned by slot s+v
  Sorter(Line&t,int s,int lam,bool stop):T(t),s(s),lam(lam),stop(stop){}
  bool goal(){ auto B=T.branch(lam,0); return B[s]||B[s+lam-1]; }
  void J(int g,int x){ T.jump(g,x); if(stop&&goal()) throw Goal{}; }
  void push(){ if(stop&&goal()) throw Goal{}; bool ch=true; while(ch){ ch=false; for(int g=1;g<=lam;g++){ auto G=T.branch(g,0); int u=-1; for(int i=0;i<=T.N;i++) if(G[i]) u=i;
        if(u<s||u>=s+lam) throw Bad{"branch leaves M"}; if(T.p[g]!=u){ if(T.p[g]>u) throw Bad{"push moved left"}; J(g,u); ch=true; } } }
    f.assign(lam,0); for(int g=1;g<=lam;g++){ int v=T.p[g]-s; if(v<0||v>=lam||f[v]) throw Bad{"not a word"}; f[v]=g; } }
  int at(int k){ for(int v=0;v<lam;v++) if(f[v]==k) return v; throw Bad{"lost"}; }
  // k at v, g>k at v+k   <->   g at v, k at v+k
  void fwd(int v){ int k=f[v],g=f[v+k]; if(g<=k) throw Bad{"trade"}; J(g,s+v); J(k,s+v+k); swap(f[v],f[v+k]); trades++; }
  void bwd(int v,int k){ int g=f[v]; if(f[v+k]!=k||g<=k) throw Bad{"trade"}; J(k,s+v); J(g,s+v+k); swap(f[v],f[v+k]); trades++; }
  // park 1..k-1 between k and the next larger length on that side, then trade (step 3 as written)
  void pass(int k,int dir){ for(int j=k-1;j>=1;j--) for(;;){ int a=at(k),b=a+dir; while(b>=0&&b<lam&&f[b]<k) b+=dir; if(b<0||b>=lam) throw Bad{"nothing to pass"};
        int x=at(j); int lo=min(a,b),hi=max(a,b); if(x>lo&&x<hi) break; pass(j,x<lo?1:-1); }
    int a=at(k); if(dir>0) fwd(a); else bwd(a-k,k); }
  // bring the word to the word w: larger lengths first
  void sortto(const V&w){ for(int k=lam-1;k>=1;k--) for(;;){ auto rank=[&](const V&h){ int r=0; for(int x:h){ if(x==k) return r; if(x>k) r++; } return r; }; int a=rank(f),b=rank(w); if(a==b) break; pass(k,a<b?1:-1); } if(f!=w) throw Bad{"not sorted"}; }
};
static int stairTop(const Line&T){ int a=0,b=T.N; for(int k=T.N;k>=1;k--){ // outer slots 0..a-1? kept as: left block 0..l, right block r..N
    if(k==T.N){ a=0;b=T.N; continue; } if(T.p[k]==a&&T.p[k]+k==b-1) b--; else if(T.p[k]==a+1&&T.p[k]+k==b) a++; else return k; } return 0; }
static void round_(Line&T,int lam){ // one round: lam joins the staircase.  outer = 0..a and b..N
  int a=0,b=T.N; for(int k=T.N-1;k>lam;k--) if(T.p[k]==a) b--; else a++;
  int L=a+1,R=T.N-b+1; if(b-a-1!=lam) throw Bad{"M"}; bool mir=L>R; if(mir){ T.mirror(); swap(L,R);} int s=L; if(R<lam-1) throw Bad{"not enough room"};
  Sorter S(T,s,lam,true); try{ S.push(); V w(lam); w[0]=lam; int c=0; for(int x:S.f) if(x!=lam) w[++c]=x; S.sortto(w); if(!S.goal()) throw Bad{"no goal"}; }catch(Goal&){}
  auto B=T.branch(lam,0); if(B[s]) T.jump(lam,s); else if(B[s+lam-1]) T.jump(lam,s-1); else throw Bad{"goal"}; if(mir) T.mirror(); }
static void toStar(Line&T){ // README Theorem 3 backwards: a 1 in d_k is moved down and out, one slide each
  auto d=[&](int k){ return k==T.N?0:T.p[k]-T.p[k+1]; }; for(;;){ int k=1; while(k<T.N&&d(k)==0) k++; if(k==T.N) break; T.jump(k,T.p[k]-1); if(stairTop(T)) throw Bad{"left the staircases"}; } for(int k=1;k<=T.N;k++) if(T.p[k]) throw Bad{"not the star"}; }
static void run(Line T,ll&rounds){ if(!T.tree()) throw Bad{"start"}; int l; while((l=stairTop(T))){ if(3*l>T.N+4) throw Bad{"left the range"}; round_(T,l); rounds++; if(stairTop(T)>=l) throw Bad{"no progress"}; } toStar(T); maxj=max(maxj,T.cnt); }
static void report(const Line&T,const string&s){ printf("BAD %s:",s.c_str()); for(int k=T.N;k>=1;k--) printf(" %d-%d",T.p[k],T.p[k]+k); puts(""); exit(1); }
template<class F> void enumTrees(int N,int top,V&p,V&c,F fn){ if(!top){ fn(); return; } for(int x=0;x+top<=N;x++) if(c[x]!=c[x+top]){ V o=c; int A=c[x],B=c[x+top]; for(int&y:c) if(y==B) y=A; p[top]=x; enumTrees(N,top-1,p,c,fn); c=o; } }
int main(int ac,char**av){ string m=av[1]; int n=atoi(av[2]);
  if(m=="all"){ int N=n-1; V p(N+1),c(N+1); iota(c.begin(),c.end(),0); ll all=0,el=0,ro=0; map<int,ll> by; enumTrees(N,N,p,c,[&]{ all++; Line T{N,p}; int l=stairTop(T); if(!l||3*l>N+4) return; el++; by[l]++; try{ run(T,ro);}catch(Bad&b){ report(T,b.s);} });
    printf("n=%d lines=%lld eligible=%lld rounds=%lld jumps=%lld trades=%lld most jumps for one line=%lld bad=0  by lambda:",n,all,el,ro,jumps,trades,maxj); for(auto&x:by) printf(" %d:%lld",x.first,x.second); puts(""); }
  if(m=="box"){ int l=n; for(int part=0;part<3;part++){ int L=part==0?0:1,R=part==2?l-1:l; if(L+R<1||(part==2&&R<1)) continue; int N=L+l+R-1; V p(N+1,0),c(N+1); iota(c.begin(),c.end(),0); // outer slots glued by hand: any tree on them would do; here checked in the glued picture
      // the outer brackets are the N-l longest; a staircase with L slots left and R right (or the star for L=0 is impossible: use the glued test)
      if(L==0){ continue; } int a=0,b=N; p[N]=0; for(int k=N-1;k>l;k--){ if(a+1<L){a++;} else b--; p[k]=(b-a==k)?a:-9; } for(int k=N;k>l;k--){ int A=c[p[k]],B=c[p[k]+k]; for(int&y:c) if(y==B) y=A; }
      ll cnt=0; jumps=trades=maxj=0; enumTrees(N,l,p,c,[&]{ cnt++; Line T{N,p}; try{ if(R>=l){ Sorter S(T,L,l,false); S.push(); V w(l); for(int i=0;i<l;i++) w[i]=l-i; S.sortto(w); maxj=max(maxj,T.cnt);} else { round_(T,l); maxj=max(maxj,T.cnt);} }catch(Bad&e){ report(Line{N,p},e.s);} });
      printf("lambda=%d L=%d R=%d (%s) inner trees=%lld jumps=%lld most=%lld bad=0\n",l,L,R,R>=l?"a":"b",cnt,jumps,maxj); } }
  if(m=="rand"){ int N=n-1,cnt=atoi(av[3]); mt19937 g(atoi(av[4])); int fix=ac>5?atoi(av[5]):0; ll ro=0,done=0; int L0=(N+4)/3; while(done<cnt){ int lam=fix?fix:2+g()%(L0-1);
      Line T{N,V(N+1,0)}; V c(N+1); iota(c.begin(),c.end(),0); auto join=[&](int x,int y){ int A=c[x],B=c[y]; for(int&z:c) if(z==B) z=A; }; // random staircase above lam, then random joins, longest first
      int bias=g()%101; join(0,N); for(int k=N-1;k>lam;k--){ T.p[k]=T.p[k+1]+((int)(g()%100)<bias); join(T.p[k],T.p[k]+k); }
      for(int k=lam;k>=1;k--){ V o; for(int x=0;x+k<=N;x++) if(c[x]!=c[x+k]) o.push_back(x); if(o.empty()) throw Bad{"greedy stuck"}; T.p[k]=o[g()%o.size()]; join(T.p[k],T.p[k]+k); }
      if(!stairTop(T)) continue; done++; try{ run(T,ro);}catch(Bad&b){ report(T,b.s);} }
    printf("n=%d random lines=%lld rounds=%lld jumps=%lld trades=%lld most jumps for one line=%lld bad=0\n",n,done,ro,jumps,trades,maxj); }
  if(m=="cost"){ for(int l=2;l<=n;l++){ int N=2*l+0; Line T{N,V(N+1)}; // slots 0..2l: one outer slot left, l right; outer brackets a staircase with left foot 0 except bracket N.. (0,k)
      for(int k=N;k>l;k--) T.p[k]=0; for(int v=0;v<l;v++) T.p[v+1]=1+v; if(!T.tree()) throw Bad{"start"}; Sorter S(T,1,l,false); S.push(); V w(l); for(int i=0;i<l;i++) w[i]=l-i; S.sortto(w); printf("lambda=%d word 1 2 .. l -> l .. 2 1: jumps=%lld\n",l,T.cnt); } }
}
