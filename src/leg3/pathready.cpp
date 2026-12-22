// exact R_p (p = first path node only) for v on 0 with j leaves and one bare path of n-1-j nodes;   Fixes gap g, h first, so it prunes on readiness and on the places above the gap.  ./pathready j n1 n2 ..
// longest bracket first; every node but v has at most 2 brackets, v has j + 1, only one neighbour of v goes on.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
struct S{int N,j,G,H,X;signed char dg[40],en[40],lo[40];int dv=0,go=0;long lines=0,r[5]={0};vector<array<signed char,40>>*pre=0;int stop=0;
 // en[s]: other end of the bare piece that starts at s (pieces hanging on v are marked by en = 0 at their free end)
 void leaf(){if(dv!=j+1||go!=1||dg[X]!=2)return;for(int g=1;g<G;g++){int k=0;while(k<N&&lo[N-k]<g&&lo[N-k]+N-k>=g)k++;bool s=true;for(int l=N-k-1;l>=1&&s;l--)if(lo[l]<g&&lo[l]+l>=g)s=false;if(s&&(g+N-k==X||g-(N-k+1)==X))return;}lines++;}
 void rec(int l){if(l==stop){array<signed char,40>a;copy(lo,lo+40,a.begin());pre->push_back(a);return;}if(!l){leaf();return;}
  if(l==X){if((X>=G)==(X>H))put(l,0,[&]{rec(l-1);});return;}int a=0,b=N-l;if(l>H){
   // the nodes above the gap have 2 places each and the N-H long brackets take one each: at most sp places stay without a long bracket
   int nh=N+1-G,sp=2*nh-(N-H),shut=0;if(sp<0)return;for(int t=max(G,l+G);t<=N;t++){shut+=2-dg[t];if(shut>sp)return;}   // slot t takes long brackets only of length >= t-G+1
   a=max(0,G-l);b=min(b,G-1);for(int i=a;i<=b;i++)put(l,i,[&]{rec(l-1);});}else for(int i=0;i<=b;i++)if(!(i<G&&i+l>=G))put(l,i,[&]{rec(l-1);});}
 template<class F>void put(int l,int i,F f){int b=i+l;if(dg[b]>=(2))return;
  if(!i){if(dv>j||en[b]==0)return;int e=en[b];int g2=dg[b]?1:0;if(go+g2>1)return;dv++;go+=g2;dg[b]++;en[e]=0;if(e!=b)en[b]=0;lo[l]=0;f();en[e]=b;en[b]=e;dg[b]--;go-=g2;dv--;return;}
  if(dg[i]>=2)return;if(en[i]==b)return;if(en[i]==0&&en[b]==0)return;int ei=en[i],eb=en[b];int g2=0;/* does a neighbour of v start to go on? */ if((ei==0&&dg[i]==1&&lo[i]==0&&nv(i))||(eb==0&&dg[b]==1&&nv(b)))g2=1;if(go+g2>1)return;
  dg[i]++;dg[b]++;go+=g2;lo[l]=i;if(ei==0){en[eb]=0;}else if(eb==0){en[ei]=0;}else{en[ei]=eb;en[eb]=ei;}
  f();if(ei==0){en[eb]=b;en[b]=eb;en[i]=0;}else if(eb==0){en[ei]=i;en[i]=ei;en[b]=0;}else{en[ei]=i;en[eb]=b;en[i]=ei;en[b]=eb;}dg[i]--;dg[b]--;go-=g2;}
 bool nv(int s){return s>cur()&&lo[s]==0;} int cur(){return -1;}
 void init(int n,int jj){N=n-1;j=jj;for(int s=0;s<40;s++)dg[s]=0,en[s]=s,lo[s]=-1;dv=go=0;}
};
int main(int c,char**v){int j=atoi(v[1]);for(int a=2;a<c;a++){int n=atoi(v[a]),N=n-1;struct J{int g,h,x;array<signed char,40>p;};vector<J>q;int D=min(7,N-1);
 for(int g=1;g<=N;g++)for(int h=0;h<N;h++)for(int x:{g+h,g-h-1})if(x>0&&x<=N){S s;s.init(n,j);s.G=g;s.H=h;s.X=x;vector<array<signed char,40>>pre;s.pre=&pre;s.stop=N-D;s.rec(N);for(auto&p:pre)q.push_back({g,h,x,p});}
 long A=0;map<array<int,3>,long>T;
 #pragma omp parallel for schedule(dynamic,8) reduction(+:A)
 for(size_t z=0;z<q.size();z++){S t;t.init(n,j);t.stop=-1;t.G=q[z].g;t.H=q[z].h;t.X=q[z].x;function<void(int)>f=[&](int l){if(l==N-D){t.rec(l);return;}t.put(l,q[z].p[l],[&]{f(l-1);});};f(N);A+=t.lines;
  #pragma omp critical
  if(t.lines)T[{q[z].g,q[z].h,q[z].x}]+=t.lines;}
 printf("leaves on v %d nodes %d: ready at p %ld\n",j,n,A);if(getenv("DIST")){for(auto&e:T)printf("  gap %d h %d p on %d: %ld",e.first[0],e.first[1],e.first[2],e.second);puts("");}fflush(stdout);}}
