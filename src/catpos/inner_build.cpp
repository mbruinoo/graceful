// Builds labellings with an inner spine node v on an asked place t along the layouts of INNER2.md, and tests them from the definition.
// build TABLES pairs-per-word seed < words
#include "solve.h"
static Tables T;
struct Bld{ Solver S; mt19937 g; W w; int L,s,t,r; Bld(int seed):S(T),g(seed){}
 int cn(int i,int j,int side){W x=w.sub(i,j);int A[2];x.sides(A);return A[(side^i)&1];}
 // piece [i,j): first on p, last on q (-1 = free)
 bool pc(int i,int j,int p,int q,Lab&a){W x=w.sub(i,j);int A[2];x.sides(A);int F=A[0],G=A[(x.L-1)&1];if(p>=F||q>=G||p<-1||q<-1)return false;
  if(p>=0&&q>=0){if(x.n()<=T.N&&x.L>1&&!T.has(x,p,q))return false;if(x.n()>T.N){int m=mu(x.n());bool ok=(p<2&&q>=m)||(q<2&&p>=m)||(F-1-p<2&&G-1-q>=m)||(G-1-q<2&&F-1-p>=m);if(!ok)return false;}S.budget=40;S.dead.clear();return S.solve(x,p,q,a)||S.tries(x,p,q,3000,6,1,a);}
  if(x.L==1)return (p<=0&&q<=0)&&S.one(x,0,0,a);
  vector<int> o(p<0?F:G);iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),g);if(o.size()>12)o.resize(12);for(int k:o){int pp=p<0?k:p,qq=p<0?q:k;if((x.L&1)&&pp==qq)continue;if(excluded(x,pp,qq))continue;S.budget=30;S.dead.clear();if(S.solve(x,pp,qq,a)||S.tries(x,pp,qq,2000,2,1,a))return true;}return false;}
 bool trip(int i,int j,int sv,int tv,Lab&a){W x=w.sub(i,j);Srch z;int A[2];x.sides(A);for(int k=0;k<20;k++){int p=g()%A[0],q=g()%A[(x.L-1)&1];if((x.L&1)&&p==q)continue;if(z.run(x,p,q,2000,true,g())==1&&z.a.s[sv-i]==tv){a=z.a;return true;}}return false;}
 // glue block C=[i,j) (lab c) with a new left piece [k,i) : hi = new piece high
 bool left(Lab&c,int i,int j,int k,bool hi,int first){W C=w.sub(i,j);int A[2];C.sides(A);int u=c.s[0];int PX=cn(k,i,i-1);int z=hi?A[0]-1-u:PX-1-u;Lab x;if(z<0||z>=PX||!pc(k,i,first,z,x))return false;c=Solver::glue(w.sub(k,i),C,x,c,!hi);return true;}
 bool right(Lab&c,int i,int j,int k,bool hi,int last){W C=w.sub(i,j);int A[2];C.sides(A);int zp=c.s[j-i-1],G=A[(j-i-1)&1];int QY=cn(j,k,j);int u=hi?G-1-zp:QY-1-zp;Lab y;if(u<0||u>=QY||!pc(j,k,u,last,y))return false;c=Solver::glue(C,w.sub(j,k),c,y,hi);return true;}
 bool ok(const Lab&a){return a.s[s]==t&&verify(w,a,a.s[0],a.s[L-1]);}
 long bad=0;
 bool attempt(){ // a random layout; offsets decide the place of v in the starting block
  int kind=g()%5; bool a=g()&1,b=g()&1; int i,j; 
  if(kind==0){ // X|M|Y, v last of X ; start with X
   i=0;j=s+1; if(j==L)return false; int k=j+1+g()%(L-j); int o=(b?0:cn(k,L,s))+(a?0:cn(j,k,s)); int tv=t-o; if(k==L)tv=t-(a?0:cn(j,L,s)); if(tv<0||tv>=cn(0,j,s))return false; int QM=cn(j,k,j);int u=a?cn(0,j,s)-1-tv:QM-1-tv; if(u<0||u>=QM)return false; Lab m,x; if(k==L){Lab c;return pc(0,j,-1,tv,c)&&right(c,0,j,L,a,-1)&&ok(c);}
   int G=cn(j,k,k-1); int q=(g()&1)?g()%G:((g()&1)?g()%min(G,3):G-1-g()%min(G,3)); if(!pc(j,k,u,q,m))return false; // XM: needs z in range of Y
   if(!pc(0,j,-1,tv,x))return false; Lab c=Solver::glue(w.sub(0,j),w.sub(j,k),x,m,a); return right(c,0,k,L,b,-1)&&ok(c);} 
  if(kind==1){ // v first of M=[s,j)
   i=s;if(!i)return false;j=s+1+g()%(L-s); int o=(a?0:cn(0,s,s))+(j<L&&!b?cn(j,L,s):0);int tv=t-o;if(tv<0||tv>=cn(s,j,s))return false; Lab c; int G=cn(s,j,j-1);int q=j==L?-1:(j==s+1?0:(int)(g()%G)); if(!pc(s,j,tv,q,c))return false; if(g()&1){if(!left(c,s,j,0,a,-1))return false;return (j==L||right(c,0,j,L,b,-1))&&ok(c);} if(j<L&&!right(c,s,j,L,b,-1))return false;return left(c,s,L,0,a,-1)&&ok(c);}
  // small B around v, maybe M beside it
  int len=2+g()%7;i=s-(int)(g()%len);j=i+len;if(i<0||j>L||w.sub(i,j).n()>13)return false; int k=kind==4&&j<L-1?j+1+g()%(L-j-1):j; bool e=g()&1; int o=(i&&!a?cn(0,i,s):0)+(k<L&&!b?cn(k,L,s):0)+(k>j&&!e?cn(j,k,s):0);int tv=t-o;if(tv<0||tv>=cn(i,j,s))return false; Lab c;if(!trip(i,j,s,tv,c))return false;
  if(k>j){int G=cn(j,k,k-1);if(!right(c,i,j,k,e,g()&1?(int)(g()%min(2,G)):G-1-(int)(g()%min(2,G))))return false;}
  if(g()&1){if(i&&!left(c,i,k,0,a,-1))return false;return (k==L||right(c,0,k,L,b,-1))&&ok(c);} if(k<L&&!right(c,i,k,L,b,-1))return false;return (!i||left(c,i,L,0,a,-1))&&ok(c);}
 bool make(W w0,int s0,int t0,int tries){ double t9=omp_get_wtime();for(int k=0;k<tries;k++){if(omp_get_wtime()-t9>8)return false;bool m=k&1;w=m?w0.rev():w0;L=w.L;s=m?L-1-s0:s0;int A[2];w.sides(A);r=A[s&1];t=(k&2)?r-1-t0:t0;if(attempt())return true;}return false;} };
int main(int c,char**v){T.load(v[1]);int N=atoi(v[2]);vector<W> ws;string x;while(cin>>x)if(x.size()<=60)ws.push_back(parse(x));long yes=0,no=0;
#pragma omp parallel for schedule(dynamic,1) reduction(+:yes,no)
 for(size_t i=0;i<ws.size();i++){Bld b(i+1);mt19937 g(i+atoi(v[3]));W w=ws[i];int A[2];w.sides(A);for(int k=0;k<N;k++){int s=g()%w.L;int R=A[s&1];int t=g()%3?g()%R:(g()%3);int two=0;for(int z=0;z<w.L;z++)two+=(z&&z<w.L-1)?!w.at(z):w.at(z);bool me=(s&&s<w.L-1)?!w.at(s):w.at(s);if(two==1&&me&&t%2)continue;if(b.make(w,s,t,20000))yes++;else{no++;
#pragma omp critical
  if(no<4)printf("  not built %s step %d place %d of %d\n",w.str().c_str(),s,t,R);}}}
 printf("words %zu: built and right %ld, not built %ld\n",ws.size(),yes,no);}
