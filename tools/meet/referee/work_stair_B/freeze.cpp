// Referee B: freeze all brackets longer than d (any forest F), let 1..d jump one at a time.  For each N, d:
//   F     = number of forests F of lengths d+1..N that occur (each has a completion, Younso Lemma 2)
//   split = those whose completions are NOT all joined
//   new   = those that split although every F + (one d-bracket) is joined: the obstruction is born at length d
//   apart = those where two d-seats exist but the graph "seat e - seat f if one jump of d joins some completions" is disconnected
//   ./freeze N
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef unsigned int ui; static int N; static vector<u> key; static u mul[20];
static vector<ui> uf; static ui find(ui x){ while(uf[x]!=x){ uf[x]=uf[uf[x]]; x=uf[x]; } return x; } static void uni(ui a,ui b){ a=find(a);b=find(b); if(a<b) uf[b]=a; else uf[a]=b; }
static void gen(int g,array<ui,16> c,u k){ if(!g){ key.push_back(k); return; } for(int x=0;x+g<=N;x++) if(c[x]!=c[x+g]){ auto o=c; ui m=c[x]|c[x+g]; for(int i=0;i<=N;i++) if(m>>i&1) o[i]=m; gen(g-1,o,k+mul[g]*x); } }
int main(int,char**av){ N=atoi(av[1]); mul[1]=1; for(int g=2;g<20;g++) mul[g]=mul[g-1]*(N+1); array<ui,16> c; for(int i=0;i<=N;i++) c[i]=1u<<i; gen(N,c,0); size_t n=key.size(); printf("N=%d trees=%zu\n",N,n); uf.resize(n); iota(uf.begin(),uf.end(),0);
  vector<bool> prevSplit; vector<ui> grp(n),pg(n); iota(pg.begin(),pg.end(),0); vector<char> ps(n,0); // pg: group at level d-1, ps: split flag of that group
  for(int d=1;d<=N;d++){ // branch of bracket d in every tree, first legal seat
    vector<pair<ui,ui>> seatpairs; vector<ui> first(n);
    #pragma omp parallel for schedule(static)
    for(size_t i=0;i<n;i++){ int x[20]; u k=key[i]; for(int g=N;g>=1;g--){ x[g]=k/mul[g]; k%=mul[g]; } ui a[16]; for(int v=0;v<=N;v++) a[v]=1u<<v; for(int g=1;g<=N;g++) if(g!=d){ a[x[g]]|=1u<<(x[g]+g); a[x[g]+g]|=1u<<x[g]; } ui m=1,o=0; while(m!=o){ ui f=m&~o; o=m; while(f){ int v=__builtin_ctz(f); f&=f-1; m|=a[v]; } } int y=0; while((m>>y&1)==(m>>(y+d)&1)) y++; u t=key[i]-mul[d]*x[d]+mul[d]*y; first[i]=lower_bound(key.begin(),key.end(),t)-key.begin(); }
    // groups at level d (same brackets longer than d), contiguous
    ui G=0; for(size_t i=0;i<n;i++){ if(i&&key[i]/mul[d+1]!=key[i-1]/mul[d+1]) G++; grp[i]=G; } G++;
    for(size_t i=0;i<n;i++) uni(i,first[i]);
    vector<char> ns(G,0); size_t split=0,nw=0,apart=0; string ex; for(size_t i=0;i<n;){ size_t j=i; while(j<n&&grp[j]==grp[i]) j++; ui r=find(i); bool s=false,sub=false; for(size_t t=i;t<j;t++){ if(find(t)!=r) s=true; if(ps[pg[t]]) sub=true; }
        // seat graph
        vector<int> h(N+1,-1); function<int(int)> hf=[&](int z){ return h[z]==z?z:h[z]=hf(h[z]); }; for(size_t t=i;t<j;t++){ int a=key[t]/mul[d]%(N+1),b=key[first[t]]/mul[d]%(N+1); if(h[a]<0) h[a]=a; if(h[b]<0) h[b]=b; h[hf(a)]=hf(b); } int cc=0; for(int z=0;z<=N;z++) if(h[z]==z) cc++; if(cc>1) apart++;
        if(s){ split++; if(!sub){ nw++; if(ex.empty()){ u k=key[i]; for(int g=N;g>d;g--){ int p=k/mul[g]%(N+1); ex+=" "+to_string(p)+"-"+to_string(p+g); } } } } ns[grp[i]]=s; i=j; }
    printf("  d=%d F=%u split=%zu new=%zu apart=%zu%s%s\n",d,G,split,nw,apart,ex.empty()?"":"  first new:",ex.c_str()); fflush(stdout); pg=grp; ps=ns; } }
