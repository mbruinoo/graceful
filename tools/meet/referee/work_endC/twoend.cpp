// Referee end_C: two-end form, tested FORWARDS from the bare definition (no sorted-gap rule, no code of end_B or src/whyend).
// A line on m dots = left slot of the bracket of each length; it fixes its tree, so "all lines on m dots" = all trees on m dots.
// From each line try every slot (or pair of slots) and every old parent; keep the result iff all lengths 1..M-1 occur once.
// Pair classes: the length counts of the two halfway lines, as in classify() of src/endgame/eg.cpp. T=1 N=2 B=4 A=8.
//   free[L] = classes with a chain to L;  both[L] = classes with a chain that starts at the end-to-end edge, no insert at an end slot.
// Also, on each pair move of class B or N from a buildable line: the halfway line has its top length exactly once (so its end dots ARE
// joined), and no new dot is on an end.  LIFT: for K -> K' keeping slot 0, the same move with v hung outside has the same class bits.
// Trees are counted (canonical form) to show that every tree on m dots is present.      usage: ./twoend MAXN
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef array<signed char,16> Ln; struct F{int fr=0,bo=0;};
static U key(const Ln&a,int m){U r=0;for(int d=1;d<m;d++)r=r*16+a[d];return r;}
static Ln unkey(U k,int m){Ln a{};for(int d=m-1;d;d--){a[d]=k%16;k/=16;}return a;}
struct Br{int l,r;};
// lengths of the line with slot q closed and its bracket dropped; returns bits: 8 graceful, 4 one-band, 2 near-miss; top = top length count
static int half(const vector<Br>&E,int M,int q,int x,int&top){int c[20]={0},lx=0,ly=0;for(auto&e:E){int L=e.r-e.l;if(e.l==q||e.r==q){ly=L;continue;}
  if(e.l<q&&q<e.r)L--;c[L]++;if(e.l==x||e.r==x)lx=L;}int dup=0,mis=0,bad=0;for(int L=1;L<=M-2;L++){if(c[L]==1)continue;if(c[L]==2&&!dup)dup=L;else if(!c[L]&&!mis)mis=L;else bad=1;}
  top=c[M-2];if(bad)return 0;if(!dup&&!mis)return 8;if(!dup||!mis)return 0;return 4|((mis==dup+1&&lx==dup&&ly==dup+2)?2:0);}
static int bitsOf(const vector<Br>&E,int M,int s0,int s1,bool*topbad=0){int b=8;for(int o=0;o<2;o++){int t,h=half(E,M,o?s0:s1,o?s1:s0,t);if(h&4){b|=4;if(h&2)b|=2;if(t!=1&&topbad)*topbad=true;}}return b;}
static bool grace(const vector<Br>&E,int M,Ln&a){a.fill(0);U u=0;for(auto&e:E){int L=e.r-e.l;if(L<1||u>>L&1)return false;u|=1ull<<L;a[L]=e.l;}return true;}
static string can(const vector<vector<int>>&A,int c,int p){vector<string>k;for(int y:A[c])if(y!=p)k.push_back(can(A,y,c));sort(k.begin(),k.end());string s="(";for(auto&x:k)s+=x;return s+")";}
static string tree(const Ln&a,int m){vector<vector<int>>A(m);for(int d=1;d<m;d++){A[a[d]].push_back(a[d]+d);A[a[d]+d].push_back(a[d]);}
  vector<int>deg(m),q,al(m,1);int left=m;for(int i=0;i<m;i++){deg[i]=A[i].size();if(deg[i]<=1)q.push_back(i);}while(left>2){vector<int>n;for(int x:q){al[x]=0;left--;for(int y:A[x])if(al[y]&&--deg[y]==1)n.push_back(y);}q=n;}
  string s;for(int x:q)s=max(s,can(A,x,-1));return s;}
int main(int c,char**v){int N=atoi(v[1]);vector<unordered_map<U,F>>S(N+1);{Ln e{};S[2][key(e,2)]={15,15};}
 long mv1=0,mv2=0,mvB=0,topBad=0,bandEnd=0,liftBad=0;
 for(int m=2;m<=N;m++){long cn[4]={0},diff=0;unordered_set<string>T;
  for(auto&it:S[m]){Ln a=unkey(it.first,m);F f=it.second;if(f.fr!=f.bo)diff++;for(int i=0;i<4;i++)cn[i]+=f.fr>>i&1;if(m<=12)T.insert(tree(a,m));
   if(m==N)continue;
   {int M=m+1;for(int s=0;s<M;s++)for(int p=0;p<M;p++)if(p!=s){vector<Br>E;for(int d=1;d<m;d++){int l=a[d],r=l+d;E.push_back({l+(l>=s),r+(r>=s)});}E.push_back({min(s,p),max(s,p)});Ln b;if(!grace(E,M,b))continue;mv1++;
      F&g=S[M][key(b,M)];g.fr|=f.fr;if(s>0&&s<M-1)g.bo|=f.bo;
      if(s>0){auto G=E;G.push_back({0,M});Ln z;if(!grace(G,M+1,z))liftBad++;}}}
   if(m+2<=N){int M=m+2;for(int s=0;s<M;s++)for(int t=s+1;t<M;t++){vector<Br>E;U u=0;bool ok=true;for(int d=1;d<m&&ok;d++){auto up=[&](int x){x+=x>=s;x+=x>=t;return x;};int l=up(a[d]),r=up(a[d]+d);if(u>>(r-l)&1)ok=false;u|=1ull<<(r-l);E.push_back({l,r});}if(!ok)continue;
      for(int p=0;p<M;p++)if(p!=s&&p!=t&&!(u>>abs(p-s)&1))for(int q=0;q<M;q++)if(q!=s&&q!=t&&abs(q-t)!=abs(p-s)&&!(u>>abs(q-t)&1)){auto G=E;G.push_back({min(s,p),max(s,p)});G.push_back({min(t,q),max(t,q)});Ln b;if(!grace(G,M,b))continue;mv2++;
        bool tb=false;int bits=bitsOf(G,M,s,t,&tb);if(bits&4){mvB++;if(tb)topBad++;if(s==0||t==M-1)bandEnd++;}
        if(s>0){auto H=G;H.push_back({0,M});if(bitsOf(H,M+1,s,t)!=bits)liftBad++;}
        F&g=S[M][key(b,M)];g.fr|=f.fr&bits;if(s>0&&t<M-1)g.bo|=f.bo&bits;}}}}
  printf("m=%d lines T %ld N %ld B %ld A %ld  trees %s  free!=both-ends-fixed %ld\n",m,cn[0],cn[1],cn[2],cn[3],m<=12?to_string(T.size()).c_str():"-",diff);fflush(stdout);unordered_map<U,F>().swap(S[m]);}
 printf("single inserts %ld, pairs %ld, of them class B %ld; halfway line of a B pair without exactly one top bracket %ld; B pair with a new end %ld; lift changes class %ld\n",mv1,mv2,mvB,topBad,bandEnd,liftBad);}
