// m_d(T): numberings 0..n-1 with no edge of length d.  input lines: n d, then parent of node 1..n-1 (parent < child)
#include <bits/stdc++.h>
int n,d,par[32]; int lab[32]; unsigned long long used; long long c;
void go(int v){ if(v==n){c++;return;} for(int l=0;l<n;l++) if(!(used>>l&1)){ if(v && abs(l-lab[par[v]])==d) continue; lab[v]=l; used|=1ULL<<l; go(v+1); used^=1ULL<<l; } }
int main(){ while(std::cin>>n>>d){ for(int i=1;i<n;i++) std::cin>>par[i]; c=0; used=0; go(0); printf("%lld\n",c); fflush(stdout);} }
