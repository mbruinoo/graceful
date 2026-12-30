// leaf step distance: for tree T (n nodes), node p: from labellings of T, how many of T's numbers must change to
// get a labelling of T+leaf at p (mod n+1)? best over units a and shifts b. usage: d n mode < trees
// mode S: start = labelling of T mod n+1 (one number, one length spare). mode Z: start = exact labelling of T mod n, cut at c.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){ int n=atoi(argv[1]); char mode=argv[2][0]; int N=n+1, M= mode=='Z'?n:N; mt19937 rng(1); string line; int worst=0; double sum=0; long cnt=0;
  while(getline(cin,line)){ istringstream is(line); vector<int> par={-1},col={0}; int a; while(is>>a){col.push_back(!col[a]); par.push_back(a);} 
   for(int p=0;p<n;p++){
    auto enumerate=[&](int mod,const vector<int>&P,const vector<int>&C,size_t cap,vector<vector<int>>&out){ int k=P.size(); vector<int> f(k);
      function<void(int,unsigned,unsigned)> rec=[&](int i,unsigned used,unsigned ul){ if(out.size()>=cap) return; if(i==k){out.push_back(f);return;}
        for(int x=0;x<mod;x++){ if(used>>x&1) continue; int d=((C[i]? x-f[P[i]]:f[P[i]]-x)+mod)%mod; if(ul>>d&1)continue; f[i]=x; rec(i+1,used|1u<<x,ul|1u<<d);} }; f[0]=0; rec(1,1,1); };
    vector<vector<int>> S,G; auto P2=par; auto C2=col; P2.push_back(p); C2.push_back(!col[p]);
    enumerate(N,P2,C2,300000,G); enumerate(M,par,col,200000,S); if(G.empty()||S.empty()) continue;
    shuffle(S.begin(),S.end(),rng); if(S.size()>60) S.resize(60);
    for(auto&s0:S){ int best=99;
      for(int c=0;c<(mode=='Z'?M:1)&&best;c++){ vector<int> s=s0; if(mode=='Z') for(int&x:s) if(x>=c) x++;
        for(auto&g:G){ for(int u=1;u<N;u++){ if(__gcd(u,N)!=1) continue; int h[32]={0},m=0; for(int i=0;i<n;i++){ int b=(s[i]-u*g[i]%N+N)%N; m=max(m,++h[b]); } best=min(best,n-m);} if(!best) break; } }
      worst=max(worst,best); sum+=best; cnt++; } } }
  printf("mode %c n=%d worst %d mean %.2f (starts %ld)\n",mode,n,worst,sum/cnt,cnt); }
