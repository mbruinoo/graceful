// swaps for a bare leg of k at slot x: choices of k different slots (not x, 0) whose brackets have the same lengths as the slots.
// all < x is forced (the greatest slot would need a longer bracket).   ./freedom k x1 x2 ..
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int k=atoi(v[1]);for(int i=2;i<c;i++){int x=atoi(v[i]);long tot=0,kept=0,pairs=0;vector<int>s;map<string,int>pat;
 function<void(int,unsigned long long,unsigned long long)>r=[&](int at,unsigned long long S,unsigned long long L){if((int)s.size()==k){if(S!=L)return;tot++;bool any=false;
   for(int g=2;g<=x;g++){bool sep=false;for(int t:s)sep|=t<g;bool ok=true;int a=x;for(int t:s){int l=abs(a-t);if(((min(a,t)<g&&max(a,t)>=g))!=(l>=g))ok=false;a=t;}if(ok&&g<=x)any=true,pairs++;}kept+=any;return;}
  for(int t=1;t<x;t++)if(!(S>>t&1)){int l=abs(at-t);if(L>>l&1)continue;s.push_back(t);r(t,S|1ULL<<t,L|1ULL<<l);s.pop_back();}};r(x,0,0);
 printf("  x=%d: %ld (%ld)",x,tot,kept);}printf("   leg %d: swaps (those that keep some gap g <= x)\n",k);}
