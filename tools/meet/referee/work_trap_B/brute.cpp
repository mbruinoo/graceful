// Referee B, from scratch. Every way out of the zigzag, by plain exhaustion; gracefulness is tested on the brackets
// themselves (no T1, T2, T4).   ./brute rlo rhi cap [K=2] : v on slot 0, K legs, starts = open lines with r nodes.
// Pairs: any two leaves hung on old nodes, the "true" condition is NOT asked (a superset of the writeup's steps).
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<short>> Line; // legs: slots from v outwards; all legs nonempty, sorted
int K=2;
static bool graceful(const Line&L,int m){ static vector<int> st(5000,0); static int t=0; ++t;
  for(auto&l:L){int p=0; for(int s:l){int d=abs(s-p); if(st[d]==t) return false; st[d]=t; p=s;}} return true;}
static bool open_(const Line&L,int m){ // some gap under every bracket, and a leaf on the length-1 bracket
  int lo=0,hi=m; bool lf=false; for(auto&l:L){int p=0; for(size_t i=0;i<l.size();i++){int s=l[i];lo=max(lo,min(s,p));hi=min(hi,max(s,p));
    if(abs(s-p)==1&&i+1==l.size()) lf=true; p=s;}} return lo<hi&&lf;}
static vector<Line> zig(int r){ vector<Line> out; for(int j=0;j<K&&r-j>=2;j++){int n=r-j; Line L(1); int a=1,b=n-1; 
   while((int)L[0].size()<n-1){L[0].push_back(b--); if((int)L[0].size()<n-1) L[0].push_back(a++);} 
   for(int i=0;i<j;i++) L.push_back({(short)(n+i)}); sort(L.begin(),L.end()); out.push_back(L);} return out;}
static void ins(const Line&L,int leg,int g,Line&M){ M=L; for(auto&l:M)for(auto&s:l) if(s>=g) s++; if(leg==(int)L.size()) M.push_back({(short)g}); else M[leg].push_back(g);}
// fast lengths test for insertion: edges list
struct Ed{int a,b;};
template<class F> void steps(const Line&L,int m,F f,int cap){ // cap = most nodes that may be added
  vector<Ed> e; for(auto&l:L){int p=0; for(int s:l){e.push_back({min(s,p),max(s,p)});p=s;}}
  mt19937 rg(1); shuffle(e.begin(),e.end(),rg); int n=L.size(); vector<int> st(m+5,0); int t=0; Line M,M2;
  int nt=n+(n<K); auto tip=[&](int i){return i<n?(int)L[i].back():0;};
  for(int i=0;i<nt;i++) for(int g=1;g<=m;g++){ ++t; int p=tip(i); if(p>=g)p++; st[abs(p-g)]=t; bool ok=true;
     for(auto&x:e){int d=x.b-x.a+(x.a<g&&x.b>=g); if(st[d]==t){ok=false;break;} st[d]=t;} 
     if(ok){ins(L,i,g,M); assert(graceful(M,m+1)); f(M,1);} }
  if(cap<2) return;
  for(int i=0;i<nt;i++) for(int j=i;j<nt;j++){ if(i==j&&!(i==n&&n+2<=K)) continue; int pi=tip(i),pj=tip(j);
    // old gaps g<=h; order inside one gap both ways
    for(int g=1;g<=m;g++)for(int h=1;h<=m;h++)for(int o=0;o<(g==h?2:1);o++){ 
      int xi=g+(h<g||(h==g&&o)), xj=h+(g<h||(h==g&&!o)); // final slots
      int di=abs(xi-(pi+(pi>=g)+(pi>=h))), dj=abs(xj-(pj+(pj>=g)+(pj>=h))); if(di==dj) continue; ++t; st[di]=t; st[dj]=t; bool ok=true;
      for(auto&x:e){int d=x.b-x.a+(x.a<g&&x.b>=g)+(x.a<h&&x.b>=h); if(st[d]==t){ok=false;break;} st[d]=t;}
      if(!ok) continue; M=L; for(auto&l:M)for(auto&s:l) s+=(s>=g)+(s>=h);
      if(i<n) M[i].push_back(xi); else M.push_back({(short)xi}); if(j<n) M[j].push_back(xj); else M.push_back({(short)xj});
      assert(graceful(M,m+2)); f(M,2);} } }
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]),cap=atoi(v[3]); if(c>4)K=atoi(v[4]); bool show=getenv("SHOW");
  for(int r=a;r<=b;r++){ vector<set<Line>> lev(cap+3); long back=0; int best=0;
    for(auto&Z:zig(r)){ assert(graceful(Z,r)&&open_(Z,r)); steps(Z,r,[&](const Line&M,int k){ if(!open_(M,r+k)){Line N=M;sort(N.begin(),N.end());lev[k].insert(N);} },cap);}
    for(int k=1;k<=cap;k++){ if(lev[k].size()) best=k; for(auto&L:lev[k]) steps(L,r+k,[&](const Line&M,int q){ if(open_(M,r+k+q)) back++; else if(k+q<=cap){Line N=M;sort(N.begin(),N.end());lev[k+q].insert(N);} },cap-k);}
    printf("r %d max %d counts",r,best); for(int k=1;k<=cap;k++) printf(" %zu",lev[k].size()); printf(" back %ld\n",back); 
    if(show) for(int k=1;k<=cap;k++) for(auto&L:lev[k]){printf("  +%d",k); for(auto&l:L){printf(" |"); if(l.size()>14)printf(" ..%zu..",l.size()-10); for(size_t i=l.size()>14?l.size()-10:0;i<l.size();i++)printf(" %d",l[i]);}puts("");}
    fflush(stdout);} }
