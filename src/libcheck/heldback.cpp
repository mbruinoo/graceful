// Lead from Chung and Hwang 1981: put 0 on a spine node v, number in zigzag from v to one end, then from v's other neighbour to the other end,
// holding back ONE number that is given to a leaf further on. They need it only when every spine node has the same number of leaves.
// Question: on caterpillars with at most 3 edges per node, how often does ONE held number (any number, any later leaf) give an alpha-labelling with v on 0?
// Word: leaves (0/1) on spine nodes 1..f; the spine has a further end node on each side (so end feet have a leaf anyway).
//   g++ -O2 -o heldback heldback.cpp && ./heldback 14 all   |  ./heldback 40 rand 2000   |  HELD=2 ./heldback 8 all   (up to two held numbers)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <random>
#include <map>
using namespace std;
int f,held=1; vector<int> w; // w[1..f]
bool tryv(int i,int dir,int s,int g,int s2=-1,int g2=-1){ // zigzag first towards dir, then the other side
  int n=f+2; for(int j=1;j<=f;j++) n+=w[j];
  static int U[400],F[400]; static char seen[900]; int lo=0,hi=n-1; memset(seen,0,n+1);
  auto take=[&](bool low){ if(low){ while(lo==s||lo==s2)lo++; return lo++; } while(hi==s||hi==s2)hi--; return hi--; };
  for(int leg=0;leg<2;leg++){ int d=leg?-dir:dir;
    for(int j=leg?i+d:i; j>=0&&j<=f+1; j+=d){ bool low=((j-i)&1)==0; 
      U[j]=take(low); if(j>=1&&j<=f&&w[j]) F[j]= j==g? s: j==g2? s2: take(!low); } }
  // alpha: v's side must be exactly the low block
  int a=0; for(int j=0;j<=f+1;j++){ if(((j-i)&1)==0)a++; if(j>=1&&j<=f&&w[j]&&((j-i)&1))a++; }
  auto ok=[&](int x,int y){ int d=abs(x-y); if(d<1||d>=n||seen[d])return false; seen[d]=1; return true; };
  for(int j=0;j<=f+1;j++){ bool low=((j-i)&1)==0; if((U[j]<a)!=low)return false; if(j>=1&&j<=f&&w[j]&&(F[j]<a)==low)return false; }
  for(int j=0;j<=f;j++) if(!ok(U[j],U[j+1]))return false;
  for(int j=1;j<=f;j++) if(w[j]&&!ok(U[j],F[j]))return false;
  return U[i]==0;
}
bool solve(int i){ int n=f+2; for(int j=1;j<=f;j++) n+=w[j];
  for(int dir=-1;dir<=1;dir+=2){ if(tryv(i,dir,-1,-1))return true;
    for(int g=1;g<=f;g++) if(w[g]) for(int s=1;s<n;s++) if(tryv(i,dir,s,g))return true; }
  if(held<2) return false;
  for(int dir=-1;dir<=1;dir+=2) for(int g=1;g<=f;g++) if(w[g]) for(int h=1;h<=f;h++) if(h!=g&&w[h])
    for(int s=1;s<n;s++) for(int t=s+1;t<n;t++) if(tryv(i,dir,s,g,t,h)) return true;
  return false; }
int main(int c,char**v){ int N=atoi(v[1]); bool all=!strcmp(v[2],"all"); mt19937 R(1); if(getenv("HELD")) held=atoi(getenv("HELD"));
  map<string,pair<long,long>> T; 
  auto run=[&](){ int z[2]={0,0},b=0; for(int j=1;j<=f;j++) if(!w[j]) z[j&1]++; b=z[0]+z[1];
    string k= b==0?"no bare spine node": (z[0]==0||z[1]==0)?"bare all on one side":"bare on both sides";
    for(int i=1;i<=f;i++){ bool r=solve(i); if(!r&&getenv("SHOW")){ printf("  fails: "); for(int j=1;j<=f;j++) printf("%d",w[j]); printf(" v=%d\n",i); } T[k].first++; T[k].second+=r; T["total"].first++; T["total"].second+=r; } };
  if(all){ for(f=1;f<=N;f++) for(int m=0;m<(1<<f);m++){ w.assign(f+2,0); for(int j=1;j<=f;j++) w[j]=m>>(j-1)&1; run(); } }
  else { f=N; for(int q=0;q<atoi(v[3]);q++){ w.assign(f+2,0); int mode=q%3; for(int j=1;j<=f;j++) w[j]= mode==0? R()%2 : mode==1? (j%2? 1: (int)(R()%2)) : R()%5>0; run(); }
         w.assign(f+2,1); run(); }
  for(auto&x:T) printf("%-24s (tree, spine node): %ld, enough: %ld (%.1f%%)\n",x.first.c_str(),x.second.first,x.second.second,100.0*x.second.second/x.second.first);
}
