// Independent test of the certificates of loops.cpp (reads only: word, p, q, t1, places).
// For each: (1) the state at sum t1 and at sum t1+8 is computed from the definition and compared in full; (2) the block is used r = 0 to 7 and 21 times
// and each result is tested from the definition (places fill both sides, sums 0..n-2 once each, labels 0..n-1 and differences 1..n-1, ends on p and q).
// Then coverage: which (tail word, p, q) with n1 <= n <= n2 nodes are reached with some r >= 0.   usage: insert cert n1 n2 [part parts]
#include "common.h"
struct St{ int a0,b0; vector<int> o0,o1; int i,j; vector<int> lp,rp; string lw,rw; bool ok; };
static St state(const Tree&T,const vector<int>&pl,int t,vector<char>&tch){ // tch: node placed before time t
 St s; s.ok=true; int L=T.w.size(); tch.assign(T.n,0); for(auto&e:T.ed) if(pl[e[0]]+pl[e[1]]<t) tch[e[0]]=tch[e[1]]=1; 
 // the two spine ends are placed from the start (their places are asked for); any other node is "placed" once one of its edges has sum < t.
 // a finished step: all its edges have sum < t
 tch[T.sp[0]]=tch[T.sp.back()]=1;
 auto fin=[&](int st){ for(int v=0;v<T.n;v++) if(T.step[v]==st) for(int u:T.nb[v]) if(pl[u]+pl[v]>=t) return false; return true; };
 int i=0,j=L-1; while(i<L&&fin(i)) i++; while(j>i&&fin(j)) j--; s.i=i; s.j=j;
 vector<char> o[2]; o[0].assign(T.S[0]+1,0); o[1].assign(T.S[1]+1,0); for(int v=0;v<T.n;v++) if(tch[v]) o[T.side[v]][pl[v]]=1;
 s.a0=0; while(o[0][s.a0]) s.a0++; s.b0=0; while(o[1][s.b0]) s.b0++; for(int x=s.a0;x<T.S[0];x++) if(o[0][x]) s.o0.push_back(x-s.a0); for(int x=s.b0;x<T.S[1];x++) if(o[1][x]) s.o1.push_back(x-s.b0);
 // placed nodes of unfinished steps, by distance from the frontier
 int mid=(i+j)/2, far=0; for(int v=0;v<T.n;v++){ int st=T.step[v]; if(st<i||st>j||!tch[v]) continue; bool l=st<=mid; int d=l?st-i:j-st; far=max(far,d); int first=v; while(first>0&&T.step[first-1]==st) first--; vector<int>&P=l?s.lp:s.rp; P.push_back(d*4+(v-first)); P.push_back(pl[v]-(T.side[v]?s.b0:s.a0)); P.push_back(T.side[v]); }
 // rp in canonical order: by d then node
 vector<array<int,3>> z; for(size_t k=0;k<s.rp.size();k+=3) z.push_back({s.rp[k],s.rp[k+1],s.rp[k+2]}); sort(z.begin(),z.end()); s.rp.clear(); for(auto&a:z) for(int x:a) s.rp.push_back(x);
 if(2*far+2>=j-i) s.ok=false; return s; }
int main(int c,char**v){ ifstream f(v[1]); int n1=atoi(v[2]),n2=atoi(v[3]),part=c>5?atoi(v[4]):0,parts=c>5?atoi(v[5]):1; string line; long N=0,badstate=0,bad=0,tests=0,ln=0; int reps[]={0,1,2,3,4,5,6,7,21}; unordered_set<string> cov; int maxn=0; map<int,long> hist;
 while(getline(f,line)){ if(ln++%parts!=part) continue; istringstream is(line); string C,w; int p,q,t1; is>>C>>w>>p>>q>>t1; Tree T(w); vector<int> pl(T.n); for(int&x:pl) if(!(is>>x)){ pl.clear(); break; } if((int)pl.size()!=T.n) {bad++;continue;} N++;
  vector<char> A,B; St s=state(T,pl,t1,A),u=state(T,pl,t1+8,B); int dl=u.i-s.i,dr=s.j-u.j;
  bool ok=s.ok&&u.ok&&u.a0-s.a0==4&&u.b0-s.b0==4&&s.o0==u.o0&&s.o1==u.o1&&s.lp==u.lp&&s.rp==u.rp&&dl>=0&&dr>=0&&dl+dr==4&&dl%2==0;
  for(int x=s.i;x<s.j&&ok;x++) if(!((w[x]=='0'&&w[x+1]=='2')||(w[x]=='2'&&w[x+1]=='0'))) ok=false; // all unfinished steps in the alternating body
  if(!ok) badstate++; hist[dl]++;
  int mid=(u.i+u.j)/2; int L=w.size();
  for(int r:reps){ // new word: steps [0,u.i) stay, then extra copies; built from w by adding 4(r-1) alternating steps at u.i
   string w2; if(r==0) w2=w.substr(0,s.i)+w.substr(u.i,u.j-u.i+1)+w.substr(s.j+1); else { string add; for(int k=0;k<4*(r-1);k++) add+=w[u.i+k%2]; w2=w.substr(0,u.i)+add+w.substr(u.i); }
   Tree R(w2); int L2=w2.size(); vector<int> P(R.n,-1); vector<int> fs(L,-1),fr(L2,-1); for(int x=T.n-1;x>=0;x--) fs[T.step[x]]=x; for(int x=R.n-1;x>=0;x--) fr[R.step[x]]=x;
   bool clash=false; auto set=[&](int st,int off,int val){ if(st<0||st>=L2){clash=true;return;} int x=fr[st]+off; if(x>=R.n||R.step[x]!=st||P[x]>=0){clash=true;return;} P[x]=val; };
   for(int x=0;x<T.n;x++){ int st=T.step[x],off=x-fs[st]; bool left=st<=mid; int sR=L-1-st; if(A[x]){ if(left) set(st,off,pl[x]); else set(L2-1-sR,off,pl[x]); }
     else if(B[x]){ for(int k=0;k<r;k++) if(left) set(st+k*dl,off,pl[x]+4*k); else set(L2-1-(sR+k*dr),off,pl[x]+4*k); }
     else set(st+(r-1)*dl,off,pl[x]+4*(r-1)); }
   tests++; if(clash||!good(R,P,p,q)||!graceful(R,P)){ bad++; if(bad<5) printf("BAD r=%d %s\n",r,line.substr(0,60).c_str()); } else { maxn=max(maxn,R.n); if(ok&&R.n>=n1&&R.n<=n2) cov.insert(w2+" "+to_string(p)+" "+to_string(q)); } } }
 printf("certificates %ld, state not equal %ld, tests %ld, failed %ld, largest labelling %d nodes; steps of the block on the left strand:",N,badstate,tests,bad,maxn); for(auto&k:hist) printf(" %d:%ld",k.first,k.second); puts("");
 if(parts>1){ ofstream o(string(v[1])+".cov"+to_string(part)); for(auto&s:cov) o<<s<<"\n"; }
 else for(int n=n1;n<=n2;n++){ long al=0,ex=0,co=0; for(auto&w:tailwords(n)){ Tree T(w); int G=T.S[T.side[T.sp.back()]]; for(int p=0;p<=2;p++) for(int q=4;q<=11&&q<G;q++){ if(excluded(T,p,q)){ex++;continue;} al++; if(cov.count(w+" "+to_string(p)+" "+to_string(q))) co++; else if(getenv("LIST")) printf("OPEN %d %s %d %d\n",n,w.c_str(),p,q); } } printf("n=%d pairs %ld excluded %ld covered %ld\n",n,al,ex,co); } }
