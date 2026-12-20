// Degree-profile census for gap inserts and peels (see NOTES.md).
// Usage: ./prof N   (old lines on N dots; inserts give N+1 dots)
// Profiles = slot-degree sequences. Sets built here:
//   BV[K]  = profiles of all bracket vectors on K dots (one bracket per length 1..K-1, any start, not nec. a tree)
//   TL[K]  = profile -> set of trees (canonical id) having a graceful line with that profile
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int K;
u64 enc(const vector<int>& d){u64 x=0;for(int v:d)x=x*16+v;return x;}
// ---------- bracket vectors
unordered_set<u64> BVset(int K){
  unordered_set<u64> S; vector<int> deg(K,0);
  function<void(int)> rec=[&](int d){
    if(d==0){S.insert(enc(deg));return;}
    for(int a=0;a+d<K;a++){deg[a]++;deg[a+d]++;rec(d-1);deg[a]--;deg[a+d]--;}
  };
  rec(K-1); return S;
}
// ---------- graceful lines
vector<vector<pair<int,int>>> lines(int K){
  vector<vector<pair<int,int>>> out; vector<int> par(K); iota(par.begin(),par.end(),0);
  vector<pair<int,int>> br(K);
  function<int(int)> find=[&](int x){while(par[x]!=x)x=par[x];return x;};
  function<void(int)> rec=[&](int d){
    if(d==0){out.push_back(vector<pair<int,int>>(br.begin()+1,br.end()));return;}
    for(int a=0;a+d<K;a++){int ra=find(a),rb=find(a+d); if(ra==rb)continue; par[ra]=rb; br[d]={a,a+d}; rec(d-1); par[ra]=ra;}
  };
  rec(K-1); return out;
}
// ---------- tree canon (AHU from centre(s))
map<string,int> canonId;
string ahu(int v,int p,const vector<vector<int>>&g){vector<string> c;for(int w:g[v])if(w!=p)c.push_back(ahu(w,v,g));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
int canon(int n,const vector<pair<int,int>>&E){
  vector<vector<int>> g(n); for(auto[a,b]:E){g[a].push_back(b);g[b].push_back(a);}
  vector<int> dg(n); vector<int> lv; for(int i=0;i<n;i++){dg[i]=g[i].size(); if(dg[i]<=1)lv.push_back(i);}
  int rem=n; while(rem>2){vector<int> nl; for(int v:lv){rem--; for(int w:g[v]) if(--dg[w]==1) nl.push_back(w);} lv=nl;}
  string best; for(int c:lv){string s=ahu(c,-1,g); if(best.empty()||s<best)best=s;}
  if(lv.size()==2){ // edge-centred: root at the edge
    int a=lv[0],b=lv[1]; string sa=ahu(a,b,g),sb=ahu(b,a,g); best="E"+min(sa,sb)+max(sa,sb);}
  auto it=canonId.find(best); if(it!=canonId.end())return it->second; int id=canonId.size(); canonId[best]=id; return id;
}
bool EG(vector<int> b){ sort(b.rbegin(),b.rend()); long s=0; for(int x:b)s+=x; if(s%2)return false; int n=b.size();
  long L=0; for(int k=1;k<=n;k++){L+=b[k-1]; long R=(long)k*(k-1); for(int i=k;i<n;i++)R+=min(b[i],k); if(L>R)return false;} return true;}
vector<int> bvec(const vector<int>&d){int n=d.size(); vector<int> b(n-1); int s=0; for(int j=n-1;j>=1;j--){s+=d[j]-1; b[j-1]=s;} return b;}
vector<int> degs(int n,const vector<pair<int,int>>&L){vector<int> d(n,0);for(auto[a,b]:L){d[a]++;d[b]++;}return d;}
bool graceful(int n,const vector<pair<int,int>>&L){vector<char> s(n,0);for(auto[a,b]:L){int d=abs(b-a);if(d<1||d>=n||s[d])return false;s[d]=1;}return true;}

// Per-tree degree-order census. Usage: ./orders K [v]
int main(int argc,char**argv){
  int K=atoi(argv[1]); bool verbose=argc>2;
  auto BV=BVset(K); vector<vector<pair<int,int>>> L; if(!getenv("NOLINES")) L=lines(K);
  map<int,unordered_set<u64>> own; map<int,vector<int>> ms; map<int,vector<pair<int,int>>> rep;
  for(auto&l:L){int t=canon(K,l); auto d=degs(K,l); own[t].insert(enc(d)); if(!ms.count(t)){auto s=d; sort(s.begin(),s.end()); ms[t]=s; rep[t]=l;}}
  // all positive compositions of 2(K-1) into K parts: EG vs BV
  long comp=0,egc=0,bvc=0,egnotbv=0,bvnoteg=0;
  vector<int> d(K);
  function<void(int,int)> rec=[&](int i,int rem){
    if(i==K-1){ if(rem<1)return; d[i]=rem; comp++; bool e=EG(bvec(d)), b=BV.count(enc(d)); egc+=e; bvc+=b; egnotbv+=e&&!b; bvnoteg+=b&&!e; return;}
    for(int x=1;x<=rem-(K-1-i);x++){d[i]=x;rec(i+1,rem-x);} };
  rec(0,2*(K-1));
  printf("K=%d: positive profiles %ld, EG-pass %ld, bracket-vector %ld, EG but no BV %ld, BV but not EG %ld\n",K,comp,egc,bvc,egnotbv,bvnoteg);
  if(getenv("NOLINES")) return 0;
  { unordered_set<u64> U; for(auto&[t,s]:own) for(u64 x:s) U.insert(x); printf("profiles realised by some graceful line (any tree): %zu of %ld bracket-vector profiles\n",U.size(),bvc); }
  long T=0,Ttight=0, sumP=0,sumE=0,sumB=0,sumO=0; double worst=1; int wt=-1;
  vector<tuple<double,int,long,long,long,long>> rows;
  for(auto&[t,s]:ms){ long P=0,E=0,B=0,O=0; auto p=s;
    do{P++; bool e=EG(bvec(p)); u64 k=enc(p); bool b=BV.count(k); bool o=own[t].count(k); E+=e;B+=b;O+=o;}while(next_permutation(p.begin(),p.end()));
    T++; sumP+=P;sumE+=E;sumB+=B;sumO+=O; if(E==B)Ttight++;
    double r=(double)O/B; rows.push_back({r,t,P,E,B,O});
  }
  printf("trees %ld: orders %ld, EG-pass %ld, BV-realised %ld, own-line %ld; trees with EG-pass == BV-realised: %ld\n",T,sumP,sumE,sumB,sumO,Ttight);
  sort(rows.begin(),rows.end());
  printf("lowest own/BV ratios:\n");
  for(int i=0;i<min<int>(8,rows.size());i++){auto[r,t,P,E,B,O]=rows[i]; printf("  ratio %.3f  orders %ld EG %ld BV %ld own %ld  degrees",r,P,E,B,O); for(int x:ms[t])printf(" %d",x); printf("  line"); for(auto[a,b]:rep[t])printf(" %d-%d",a,b); printf("\n");}
  printf("highest:\n"); for(int i=max<int>(0,rows.size()-3);i<(int)rows.size();i++){auto[r,t,P,E,B,O]=rows[i]; printf("  ratio %.3f  orders %ld EG %ld BV %ld own %ld  degrees",r,P,E,B,O); for(int x:ms[t])printf(" %d",x); printf("\n");}
}
