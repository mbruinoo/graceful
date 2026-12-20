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
int main(int argc,char**argv){
  int N=atoi(argv[1]);
  auto BV1=BVset(N+1), BV0=BVset(N-1);
  auto L0=lines(N), L1=lines(N+1), Lm=lines(N-1);
  unordered_map<u64,set<int>> TL1, TLm;
  for(auto&L:L1) TL1[enc(degs(N+1,L))].insert(canon(N+1,L));
  for(auto&L:Lm) TLm[enc(degs(N-1,L))].insert(canon(N-1,L));
  fprintf(stderr,"lines %zu %zu %zu  BV profiles %zu\n",Lm.size(),L0.size(),L1.size(),BV1.size());
  // inserts
  long cnt[7]={0}; // 0 success,1 EG-fail,2 EG ok but no BV,3 BV but no tree line,4 tree line not this tree,5 this tree (geometry)
  long ecnt[2][2]={{0}}; // [profile-infeasible][e!=0 or unsorted] split
  long unsortedC=0, chargeC=0, parC=0, ineqC=0, parMismatch=0; map<int,array<long,6>> ebyc;
  for(auto&L:L0){ auto d0=degs(N,L);
    for(int v=0;v<N;v++){
      int tid=-1;
      for(int g=0;g<=N;g++){
        auto sh=[&](int p){return p<g?p:p+1;};
        vector<pair<int,int>> NL; for(auto[a,b]:L)NL.push_back({sh(a),sh(b)}); int pv=sh(v); NL.push_back({min(g,pv),max(g,pv)});
        if(graceful(N+1,NL)){cnt[0]++;continue;}
        if(tid<0) tid=canon(N+1,NL);
        auto d=degs(N+1,NL); u64 key=enc(d); int c;
        int k0=0; for(auto[a,b]:L) if(a<g&&b>=g)k0++; int k0e=k0+abs(pv-g)-N; if(k0e<0)k0e=-k0e;
        { auto bb=bvec(d); long sm=0; for(int x:bb)sm+=x; if(sm%2) parC++; else if(!EG(bb)) ineqC++; if(sm%2 != ((k0e)&1)) parMismatch++; }
        if(!EG(bvec(d))) c=1; else if(!BV1.count(key)) c=2; else { auto it=TL1.find(key); if(it==TL1.end()) c=3; else if(!it->second.count(tid)) c=4; else c=5; }
        cnt[c]++;
        // sorted / charge decomposition
        int k=0; vector<int> cr; for(auto[a,b]:L) if(a<g&&b>=g){k++;cr.push_back(b-a);} 
        sort(cr.begin(),cr.end()); bool sorted=true; for(int i=0;i<k;i++) if(cr[i]!=N-k+i) sorted=false;
        int dl=abs(pv-g); int e=k+dl-N; // new line has N+1 dots, lengths 1..N
        bool geomfail = (!sorted)||(e!=0);
        if(!sorted)unsortedC++; if(e!=0)chargeC++;
        ecnt[c<=2][e!=0]++; ebyc[e][c]++;
      }
    }
  }
  long F=cnt[1]+cnt[2]+cnt[3]+cnt[4]+cnt[5];
  printf("N=%d inserts: success %ld, failures %ld\n",N,cnt[0],F);
  const char*nm[]={"","(a) EG-violating","(b) EG ok, no bracket vector","(c) bracket vector, no tree line","(d) tree line, not of T+leaf","(e) line of T+leaf exists (geometry only)"};
  for(int c=1;c<=5;c++) printf("  %-45s %9ld  %.3f\n",nm[c],cnt[c],(double)cnt[c]/F);
  printf("  failures with unsorted gap %ld, with charge e!=0 %ld\n",unsortedC,chargeC);
  printf("  profile infeasible (a+b): e!=0 %ld, e=0 %ld ; profile feasible: e!=0 %ld, e=0 %ld\n",ecnt[1][1],ecnt[1][0],ecnt[0][1],ecnt[0][0]);
  printf("  EG failures: odd sum (parity) %ld, inequality with even sum %ld; parity vs e-odd mismatches %ld\n",parC,ineqC,parMismatch);
  printf("  charge e among failures, by class a..e:\n"); for(auto&[e,a]:ebyc) printf("    e=%3d: %ld %ld %ld %ld %ld\n",e,a[1],a[2],a[3],a[4],a[5]);
  // stuck lines and degree-blocked peels
  long stuck=0, allBV=0, allTree=0, someBV=0; long leaves=0, lBV=0, lTree=0;
  for(auto&L:L0){ auto d0=degs(N,L); bool any=false; int nl=0,nbv=0,ntr=0;
    vector<pair<int,int>> res;
    for(int x=0;x<N;x++) if(d0[x]==1){
      int p=-1; for(auto[a,b]:L){if(a==x)p=b; if(b==x)p=a;}
      auto sh=[&](int q){return q<x?q:q-1;};
      vector<pair<int,int>> NL; for(auto[a,b]:L) if(a!=x&&b!=x) NL.push_back({sh(a),sh(b)});
      if(graceful(N-1,NL)){any=true;break;}
      nl++; auto d=degs(N-1,NL); u64 key=enc(d);
      int tid=canon(N-1,NL);
      bool bvok=BV0.count(key); auto it=TLm.find(key); bool trok= it!=TLm.end() && it->second.count(tid);
      if(!bvok)nbv++; if(!trok)ntr++;
    }
    if(any)continue; stuck++; leaves+=nl; lBV+=nbv; lTree+=ntr;
    if(nbv==nl)allBV++; if(ntr==nl)allTree++; if(nbv>0)someBV++;
  }
  printf("stuck lines %ld; every peel blocked by no-bracket-vector profile: %ld; by no-line-of-(T-leaf) profile: %ld; some peel BV-blocked: %ld\n",stuck,allBV,allTree,someBV);
  printf("  leaves of stuck lines %ld: BV-blocked %ld, tree-profile-blocked %ld\n",leaves,lBV,lTree);
}
