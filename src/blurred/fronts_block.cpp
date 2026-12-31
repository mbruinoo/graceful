// FRONTS.md: joint search for a start and a block that triples.  Pieces are trees, two-coloured: colour 0 = low numbers, 1 = high numbers.
// start: a tree with m edges, places exactly 0..m-1.  block: a tree with 2m+1 edges, places exactly {m,...,3m-1,3m+1}.
// block numbers t: different on a side, also after dividing by 3, 9, 27, ...; a start number divided by 1, 3, 9, ... is never a block number.
// usage: fronts_block shape k seed seconds Thigh Tlow steps   shapes: comb (k spine nodes, one leaf each), fork (k spine nodes, each with a hanging node with two leaves), two (k spine nodes, two leaves each)
// the start has the same spine: two leaves at each spine node for two, one further node at each for comb and fork (for fork: the hanging nodes; their leaves are placed later).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <ctime>
#include <random>
#include <vector>
#include <string>
using namespace std;
int n;vector<vector<int>> g;vector<int> col,st;
int add(int p,int s){int v=n++;g.push_back({});st.push_back(s);col.push_back(p<0?0:1-col[p]);if(p>=0){g[p].push_back(v);g[v].push_back(p);}return v;}
int main(int c,char**a){string sh=a[1];int k=atoi(a[2]);mt19937_64 R(atoi(a[3]));double lim=atof(a[4]),TH=c>5?atof(a[5]):.7,TL=c>6?atof(a[6]):.25;long L=c>7?atol(a[7]):20000000;
  int p=-1;if(sh!="star"&&sh!="five")for(int i=0;i<k;i++){p=add(p,0);if(sh=="comb")add(p,0);if(sh=="two"){add(p,0);add(p,0);}if(sh[0]=='d')for(int q=atoi(sh.c_str()+1);q--;)add(p,0);if(sh=="fork"){int f=add(p,0);add(f,0);add(f,0);}}
  if(sh=="star"){for(int i=0;i<2;i++){p=add(-1,0);col[p]=i;for(int j=0;j<12;j++)add(p,0);}p=add(-1,0);add(p,0);}   // the known block: calibration
  if(sh=="five"){for(int i=0;i<k;i++){p=add(-1,0);col[p]=i%2;for(int j=0;j<5;j++)add(p,0);}}
  int nb=n,e=0;for(auto&x:g)e+=x.size();e/=2;if(e%2==0){printf("even number of edges\n");return 1;}
  int m=(e-1)/2;int per=sh[0]=='d'?atoi(sh.c_str()+1):sh=="two"?2:1;if(sh=="star"){p=add(-1,1);for(int j=0;j<5;j++)add(p,1);p=add(p,1);for(int j=0;j<6;j++)add(p,1);}else{p=add(-1,1);for(int j=0,i=0;i<m;j++){if(j){p=add(p,1);i++;}for(int q=0;q<per&&i<m;q++){add(p,1);i++;}}}
  const int MX=700;vector<int> want(MX,0);const int OF=350;for(int z=m;z<3*m;z++)want[z]=1;for(int z=0;z<m;z++)want[OF+z]=1;  /* start edges are counted at OF+place */want[3*m+1]=1;int TM=3*m;
  vector<int> t(n),cnt(MX,0);vector<vector<int>> B(2,vector<int>(MX,0)),S=B;
  auto clash=[&](int v,int x){int s=col[v];if(st[v]){int q=S[s][x];for(int y=x;y>0;y/=3)q+=B[s][y];if(x==0)q+=B[s][0];return q;}
    int q=B[s][x]+(x==0?5:0);for(int y=x/3;y>0;y/=3)q+=B[s][y];int lo=x,hi=x+1;q+=S[s][x];while(1){lo*=3;hi*=3;if(lo>TM||lo==0)break;for(int y=lo;y<hi&&y<=TM;y++)q+=B[s][y]+S[s][y];}return q;};
  auto pl=[&](int z,int d){int b;if(d>0)b=(cnt[z]==0&&want[z])?-1:1;else b=(cnt[z]==1&&want[z])?1:-1;cnt[z]+=d;return b;};
  auto put=[&](int v,int x,int d){(st[v]?S:B)[col[v]][x]+=d;};
  clock_t t0=clock();int bestall=999;long hits=0;uniform_real_distribution<double> U(0,1);
  while((double)(clock()-t0)/CLOCKS_PER_SEC<lim){
    fill(cnt.begin(),cnt.end(),0);for(auto&u:B)fill(u.begin(),u.end(),0);S=B;int cost=0;for(int z=0;z<MX;z++)cost+=want[z];
    for(int v=0;v<n;v++){t[v]=st[v]?R()%(m/2+2):1+R()%(m+3);cost+=2*clash(v,t[v]);put(v,t[v],1);}
    for(int v=0;v<n;v++)for(int w:g[v])if(w<v)cost+=pl(st[v]*OF+t[v]+t[w],1);
    for(long i=0;i<L;i++){double T=TH;if(i%64==0||1)T=TH+(TL-TH)*i/L;int v=R()%n,o=t[v],x,mx=st[v]?m:TM;if(R()%3)x=o+(int)(R()%9)-4;else x=R()%(mx+1);if(x<0||x>mx||x==o)continue;
      put(v,o,-1);int d=2*clash(v,x)-2*clash(v,o);for(int w:g[v])d+=pl(st[v]*OF+o+t[w],-1);for(int w:g[v])d+=pl(st[v]*OF+x+t[w],1);
      if(d<=0||U(R)<exp(-d/T)){put(v,x,1);t[v]=x;cost+=d;if(cost<bestall)bestall=cost;if(cost==2)hits++;if(cost==0)goto ok;}
      else{for(int w:g[v])pl(st[v]*OF+x+t[w],-1);for(int w:g[v])pl(st[v]*OF+o+t[w],1);put(v,o,1);}
      if((i&0xfffff)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>lim)break;}
    continue;
    ok:printf("FOUND %s k=%d m=%d block",sh.c_str(),k,m);for(int v=0;v<n;v++){if(v==nb)printf(" start");printf(" %c%d",col[v]?'H':'L',t[v]);}printf("\n");return 0;}
  printf("none %s k=%d m=%d best cost %d, times at cost 2: %ld\n",sh.c_str(),k,m,bestall,hits);}
