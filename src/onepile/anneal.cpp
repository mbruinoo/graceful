// Random search for a positive seed with top number M = round(ratio*s): distinct numbers on the
// non-root nodes, root 0, edge lengths equal to the numbers as a set.  Cost = lengths unmatched.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <string>
#include <chrono>
using namespace std;
mt19937 rng;
vector<int> tree_(const string&kind,int s){
  vector<int> p(s,-1);
  for(int i=1;i<s;i++){
    if(kind=="random")p[i]=rng()%i;
    else if(kind=="path")p[i]=i-1;
    else if(kind=="binary")p[i]=(i-1)/2;
    else if(kind=="legs2")p[i]=(i%2)?0:i-1;
    else if(kind=="caterpillar")p[i]=(i%2)?max(0,i-2):i-1;
  }
  return p;
}
int main(int argc,char**argv){
  double budget=argc>1?atof(argv[1]):5;
  for(string kind:{"random","binary","legs2","caterpillar","path"}) for(int s:{20,50,100,200,500,1000}) {
    printf("%-12s s=%4d:",kind.c_str(),s);
    for(double ratio:{1.05,1.5,3.0}){
      rng.seed(12345+s); vector<int> p=tree_(kind,s); int M=(int)lround(ratio*s);
      vector<vector<int>> ch(s); for(int i=1;i<s;i++)ch[p[i]].push_back(i);
      vector<int> lab(s,0),at(M+1,0); { vector<int>v; for(int x=1;x<=M;x++)v.push_back(x); shuffle(v.begin(),v.end(),rng); for(int i=1;i<s;i++){lab[i]=v[i-1];at[v[i-1]]=i;} }
      // mult[x] = number of edges of length x ; cost = sum |mult[x]-[x is a label]|
      vector<int> mult(M+1,0); for(int i=1;i<s;i++)mult[abs(lab[i]-lab[p[i]])]++;
      auto term=[&](int x){ return x? abs(mult[x]-(at[x]?1:0)) : 5*mult[0]; };
      long cost=0; for(int x=0;x<=M;x++)cost+=term(x);
      double T=1.0; auto t0=chrono::steady_clock::now(); long it=0;
      auto addlen=[&](int x,int d){ cost-=term(x); mult[x]+=d; cost+=term(x); };
      auto setat=[&](int x,int v){ cost-=term(x); at[x]=v; cost+=term(x); };
      auto change=[&](int i,int x){ // give node i the number x (swap with its holder)
        int y=lab[i], j=at[x];
        auto edges=[&](int n,int d){ if(n)addlen(abs(lab[n]-lab[p[n]]),d); for(int c:ch[n]) if(c!=i&&c!=j || n!=p[c]) addlen(abs(lab[c]-lab[n]),d); };
        // collect edges touched
        int E[4096],ne=0; auto push=[&](int c){for(int q=0;q<ne;q++)if(E[q]==c)return; if(ne<4096)E[ne++]=c;};
        push(i); for(int c:ch[i])push(c); if(j){push(j); for(int c:ch[j])push(c);} (void)edges;
        for(int q=0;q<ne;q++){int c=E[q];addlen(abs(lab[c]-lab[p[c]]),-1);}
        lab[i]=x; if(j)lab[j]=y; setat(x,i); setat(y,j);
        for(int q=0;q<ne;q++){int c=E[q];addlen(abs(lab[c]-lab[p[c]]),1);} };
      while(cost){
        it++; if((it&1023)==0){ double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count(); if(el>budget)break; T=max(0.08,T*0.999); if(T<=0.08&&rng()%4000==0)T=0.6; }
        int i=1+rng()%(s-1), x;
        if(rng()%2){ // aim: make one edge at i have a missing length
          int d=0; for(int tr=0;tr<40;tr++){int c=1+rng()%M; if(at[c]&&!mult[c]){d=c;break;}}
          if(!d)d=1+rng()%M;
          int nb=p[i]; if(!ch[i].empty()&&rng()%2)nb=ch[i][rng()%ch[i].size()];
          x=lab[nb]+((rng()&1)?d:-d); if(x<1||x>M)x=1+rng()%M;
        } else x=1+rng()%M;
        if(x==lab[i])continue;
        long old=cost; int y=lab[i]; change(i,x);
        if(cost>old && exp((old-cost)/T) < (rng()%1000000)/1e6) change(i,y);
      }
      double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
      if(!cost){ // independent check
        vector<int> a(M+1,0),b(M+1,0); for(int i=1;i<s;i++){a[lab[i]]++;b[abs(lab[i]-lab[p[i]])]++;}
        bool ok=true; for(int x=0;x<=M;x++)if(a[x]!=b[x]||a[x]>1)ok=false; printf("  %.2fs: %s %.1fs",ratio,ok?"built":"BAD",el); }
      else printf("  %.2fs: left %ld",ratio,cost);
      fflush(stdout);
    }
    printf("\n");
  }
}
