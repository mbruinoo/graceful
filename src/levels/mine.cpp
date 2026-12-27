// Three-level mine.  ./mine N [LV]  : every graceful labelling on N nodes with at most LV levels (default 3), all trees,
// grouped by tree (canonical bracket name).  For each tree and node orbit: does some labelling take a leaf there (still <= LV
// levels)?  same with the labelling reachable from one edge by single inserts (class S) or by one/two-leaf inserts (class D).
// Output: totals, first failures.  Mirror images are both listed (no symmetry cut) so counts are of labellings with nodes named by numbers.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
#include <cstdint>
using namespace std; typedef unsigned long long u64; typedef vector<int> VI;
int N,LV=3; 
// a labelling = pos[d] (lower end of the edge of length d), d=1..n-1
struct Lab{ int n; signed char p[24]; };
u64 keyOf(const Lab&L){ u64 k=1; for(int d=1;d<L.n;d++) k=k*(L.n-d)+L.p[d]; return k; } // mixed radix; product (n-1)! fits to n=20
unordered_map<u64,char> memo[24];
// peel a set of one or two leaves
void degs(const Lab&L,int*dg){ memset(dg,0,sizeof(int)*L.n); for(int d=1;d<L.n;d++) dg[(int)L.p[d]]++,dg[L.p[d]+d]++; }
bool peel(const Lab&L,int x,int y,Lab&R){ // y=-1 for single; assumes leaves, not adjacent
  int c=y<0?1:2; if(y>=0&&y<x) swap(x,y); R.n=L.n-c; unsigned used=0; 
  for(int d=1;d<L.n;d++){ int a=L.p[d],b=a+d; if(a==x||b==x||(y>=0&&(a==y||b==y))) continue; int na=a-(a>x)-(y>=0&&a>y),nb=b-(b>x)-(y>=0&&b>y); int e=nb-na; if(e<1||e>=R.n||(used>>e&1)) return false; used|=1u<<e; R.p[e]=na; } return true; }
// status bits: 1 = S reachable, 2 = D reachable
int reach(const Lab&L){ if(L.n<=2) return 3; u64 k=keyOf(L); auto it=memo[L.n].find(k); if(it!=memo[L.n].end()) return it->second; int dg[24]; degs(L,dg); int r=0; Lab R; int lf[24],nl=0; for(int i=0;i<L.n;i++) if(dg[i]==1) lf[nl++]=i;
  for(int i=0;i<nl&&r!=3;i++) if(peel(L,lf[i],-1,R)) r|=reach(R);
  if(!(r&2)&&L.n>3) for(int i=0;i<nl&&!(r&2);i++) for(int j=i+1;j<nl;j++) if(peel(L,lf[i],lf[j],R)) if(reach(R)&2){ r|=2; break; }
  memo[L.n][k]=r; return r; }
struct T{ long cnt=0,cs=0,cd=0,uni=0; unsigned orb=0,got=0,gs=0,gd=0; Lab ex; };
map<string,T> tab; 
VI adj[24]; 
string code(int v,int p,vector<pair<string,int>>*top){ vector<pair<string,int>> c; for(int w:adj[v]) if(w!=p) c.push_back({code(w,v,0),w}); sort(c.begin(),c.end()); string s="("; for(auto&q:c) s+=q.first; if(top)*top=c; return s+")"; }
int sz[24]; 
void canon(const Lab&L,string&name,int*orb){ int n=L.n; for(int i=0;i<n;i++) adj[i].clear(); for(int d=1;d<n;d++){ int a=L.p[d]; adj[a].push_back(a+d); adj[a+d].push_back(a);} 
  // rooted codes at every node: orbit of v = rooted code; name = smallest among centres... use max code
  static vector<string> rc; rc.assign(n,""); for(int i=0;i<n;i++) rc[i]=code(i,-1,0); vector<string> s=rc; sort(s.begin(),s.end()); s.erase(unique(s.begin(),s.end()),s.end()); name=s[0]; for(int i=0;i<n;i++) orb[i]=lower_bound(s.begin(),s.end(),rc[i])-s.begin(); }
int comp[24],h[24]; Lab cur; long total=0; vector<Lab> all;
void rec(int d){ if(d==0){ total++; int lo=99,hi=-99; for(int i=0;i<N;i++) lo=min(lo,h[i]),hi=max(hi,h[i]);
    string nm; int orb[24]; canon(cur,nm,orb); T&t=tab[nm]; if(!t.cnt){ t.ex=cur; } t.cnt++; unsigned m=0; for(int i=0;i<N;i++) t.orb|=1u<<orb[i]; unsigned ports=0;
    for(int g=0;g<=N;g++){ int k=0; bool ok=true; for(int e=N-1;e;e--) if(cur.p[e]<g&&cur.p[e]+e>=g){ if(k!=N-1-e){ ok=false; break; } k++; } if(!ok) continue; int l=N-k; 
      if(g-l>=0){ int v=g-l; if(max(hi,h[v]+1)-lo<LV) m|=1u<<orb[v],ports|=1u<<v; } if(g+l-1<N){ int v=g+l-1; if(hi-min(lo,h[v]-1)<LV) m|=1u<<orb[v],ports|=1u<<v; } }
    int r=reach(cur); t.got|=m; if(r&1) t.cs++,t.gs|=m; if(r&2) t.cd++,t.gd|=m; if(m==t.orb) t.uni++; return; }
  for(int a=0;a+d<N;a++){ int b=a+d,ca=comp[a],cb=comp[b]; if(ca==cb) continue; int sh=h[a]+1-h[b]; int sc[24],shh[24]; memcpy(sc,comp,sizeof sc); memcpy(shh,h,sizeof shh); int lo=99,hi=-99; for(int i=0;i<N;i++){ if(comp[i]==cb) comp[i]=ca,h[i]+=sh; if(comp[i]==ca) lo=min(lo,h[i]),hi=max(hi,h[i]); }
    if(hi-lo<LV){ cur.p[d]=a; rec(d-1); } memcpy(comp,sc,sizeof sc); memcpy(h,shh,sizeof shh); } }
int main(int c,char**v){ N=atoi(v[1]); if(c>2) LV=atoi(v[2]); cur.n=N; for(int i=0;i<N;i++) comp[i]=i,h[i]=0; rec(N-1); 
  int fg=0,fs=0,fd=0,fu=0,ns=0,nd=0; long cs=0,cd=0; auto pr=[&](const char*w,const string&s,T&t,unsigned g,int&k){ k++; if(k<=4||getenv("FULL")) printf("   %s %s  labellings %ld S %ld D %ld  orbits %d  missing %d\n",w,s.c_str(),t.cnt,t.cs,t.cd,__builtin_popcount(t.orb),__builtin_popcount(t.orb&~g)); };
  for(auto&q:tab){ T&t=q.second; cs+=t.cs; cd+=t.cd; if(t.got!=t.orb) pr("ANY-FAIL",q.first,t,t.got,fg); if(t.gs!=t.orb) pr("S-FAIL",q.first,t,t.gs,fs); if(t.gd!=t.orb) pr("D-FAIL",q.first,t,t.gd,fd); if(!t.uni) pr("NO-UNIVERSAL",q.first,t,t.orb,fu); ns+=!t.cs; nd+=!t.cd; }
  printf("n=%d levels<=%d trees %zu labellings %ld S-built %ld D-built %ld | trees with a node not served: any %d, S %d, D %d; no one labelling serves all nodes %d; not S-built %d, not D-built %d\n",N,LV,tab.size(),total,cs,cd,fg,fs,fd,fu,ns,nd);
  if(getenv("DUMP")){ FILE*f=fopen(getenv("DUMP"),"w"); for(auto&q:tab){ T&t=q.second; fprintf(f,"%s %ld %ld %ld %ld %d %d %d %d\n",q.first.c_str(),t.cnt,t.cs,t.cd,t.uni,__builtin_popcount(t.orb),__builtin_popcount(t.got),__builtin_popcount(t.gs),__builtin_popcount(t.gd)); } fclose(f); } }
