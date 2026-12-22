// exact R_p and number of lines for v on 0 with j leaves and one bare path of n-1-j nodes; p = the 1st, 2nd, 3rd, 4th node of the path.  ./pathcount j n1 n2 ..
// longest bracket first; every node but v has at most 2 brackets, v has j + 1, only one neighbour of v goes on.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
struct S{int N,j;signed char dg[40],en[40],lo[40];int dv=0,go=0;long lines=0,r[5]={0};vector<array<signed char,40>>*pre=0;int stop=0;
 // en[s]: other end of the bare piece that starts at s (pieces hanging on v are marked by en = 0 at their free end)
 void leaf(){if(dv!=j+1||go!=1)return;lines++;int M=N;int nb[40][2],c[40]={0};int w1=0;for(int l=1;l<=M;l++){int a=lo[l],b=a+l;if(!a){if(dg[b]==2)w1=b;continue;}nb[a][c[a]++]=b;nb[b][c[b]++]=a;}
  unsigned long long R=0;for(int g=1;g<=M;g++){int k=0;while(k<M&&lo[M-k]<g&&lo[M-k]+M-k>=g)k++;bool s=true;for(int l=M-k-1;l>=1&&s;l--)if(lo[l]<g&&lo[l]+l>=g)s=false;if(!s)continue;int x=g-(M-k+1);if(x>=0)R|=1ULL<<x;x=g+M-k;if(x<=M)R|=1ULL<<x;}
  int u=w1,p=0;for(int i=1;i<=4&&u;i++){r[i]+=R>>u&1;int nx=0;for(int t=0;t<c[u];t++)if(nb[u][t]!=p)nx=nb[u][t];p=u;u=nx;}}
 void rec(int l){if(l==stop){array<signed char,40>a;copy(lo,lo+40,a.begin());pre->push_back(a);return;}if(!l){leaf();return;}
  for(int i=0;i+l<=N;i++)put(l,i,[&]{rec(l-1);});}
 template<class F>void put(int l,int i,F f){int b=i+l;if(dg[b]>=(2))return;
  if(!i){if(dv>j||en[b]==0)return;int e=en[b];int g2=dg[b]?1:0;if(go+g2>1)return;dv++;go+=g2;dg[b]++;en[e]=0;if(e!=b)en[b]=0;lo[l]=0;f();en[e]=b;en[b]=e;dg[b]--;go-=g2;dv--;return;}
  if(dg[i]>=2)return;if(en[i]==b)return;if(en[i]==0&&en[b]==0)return;int ei=en[i],eb=en[b];int g2=0;/* does a neighbour of v start to go on? */ if((ei==0&&dg[i]==1&&lo[i]==0&&nv(i))||(eb==0&&dg[b]==1&&nv(b)))g2=1;if(go+g2>1)return;
  dg[i]++;dg[b]++;go+=g2;lo[l]=i;if(ei==0){en[eb]=0;}else if(eb==0){en[ei]=0;}else{en[ei]=eb;en[eb]=ei;}
  f();if(ei==0){en[eb]=b;en[b]=eb;en[i]=0;}else if(eb==0){en[ei]=i;en[i]=ei;en[b]=0;}else{en[ei]=i;en[eb]=b;en[i]=ei;en[b]=eb;}dg[i]--;dg[b]--;go-=g2;}
 bool nv(int s){return s>cur()&&lo[s]==0;} int cur(){return -1;}
 void init(int n,int jj){N=n-1;j=jj;for(int s=0;s<40;s++)dg[s]=0,en[s]=s,lo[s]=-1;dv=go=0;}
};
int main(int c,char**v){int j=atoi(v[1]);for(int a=2;a<c;a++){int n=atoi(v[a]);S s;s.init(n,j);vector<array<signed char,40>>pre;s.pre=&pre;s.stop=max(1,n-1-6);s.rec(n-1);long A=0,R[5]={0};
 #pragma omp parallel for schedule(dynamic,1) reduction(+:A,R[:5])
 for(size_t z=0;z<pre.size();z++){S t;t.init(n,j);t.stop=0;t.stop=-1;function<void(int)>go=[&](int l){if(l==s.stop){t.rec(l);return;}t.put(l,pre[z][l],[&]{go(l-1);});};go(n-1);A+=t.lines;for(int i=1;i<5;i++)R[i]+=t.r[i];}
 printf("leaves on v %d nodes %d: lines %ld, ready at path node 1..4: %ld %ld %ld %ld\n",j,n,A,R[1],R[2],R[3],R[4]);fflush(stdout);}}
