// PATHLIKE.md: can ONE bare path fill a given block with holes exactly?
// Numbers: low 0..a-1, high 0..b-1 minus holes; places (sums low+high) 0..M-1 minus holes; edges join low to high, place = sum.
// Path = all numbers, every place once.  Rules: e1+e2 = 2*sum(num)-sum(places);  S = sum of (low-high)^2 = 4 sum u^2 -2e1^2-2e2^2 - sum z^2.
// For each random hole pattern and EVERY pair of ends allowed by the rules (S>=#odd places), search exactly (places in increasing order).
// use: holes a b hn hp samples seed
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int a,b; vector<int> pl; int need[2][64],par[128]; ll nodes,cap=20000000; int sfx;
int fnd(int x){while(par[x]!=x)x=par[x];return x;}
// need = remaining degree; ends have 1, others 2, holes 0
bool rec(int i){ if(++nodes>cap) return false; if(i==(int)pl.size()) return true; int z=pl[i];
  // a number u with need>0 must still have partner >= z-u ; low u max place u+b-1
  if(i>0){ int zz=z; for(int u=0;u<a;u++) if(need[0][u]&&u+b-1<zz) return false; for(int u=0;u<b;u++) if(need[1][u]&&u+a-1<zz) return false; }
  for(int k=0;k<=z;k++){ int x=(z/2)+((k&1)?(k+1)/2:-(k/2)); if(x<0||x>=a) continue; int y=z-x; if(y<0||y>=b) continue; if(!need[0][x]||!need[1][y]) continue;
    int r=fnd(x),s=fnd(64+y); if(r==s) continue; par[r]=s; need[0][x]--;need[1][y]--; 
    bool ok=rec(i+1); par[r]=r; need[0][x]++;need[1][y]++; if(ok) return true; if(nodes>cap) return false; }
  return false; }
int main(int c,char**v){ a=atoi(v[1]);b=atoi(v[2]);int hn=atoi(v[3]),hp=atoi(v[4]),N=atoi(v[5]);mt19937 R(atoi(v[6])); bool verb=c>7;
  ll neg=0,negyes=0,tot=0,yes=0,unk=0,pat=0,patany=0,patposs=0; map<int,array<int,2>> byS; vector<string> fails;
  for(int t=0;t<N;t++){ set<int> H,Q; while((int)H.size()<hn)H.insert(R()%(a+b)); int m=a+b-hn; int M=m-1+hp; while((int)Q.size()<hp)Q.insert(R()%M);
    pl.clear(); ll sz=0,sz2=0; int odd=0; for(int z=0;z<M;z++) if(!Q.count(z)){pl.push_back(z);sz+=z;sz2+=z*z;odd+=z&1;}
    vector<pair<int,int>> num; ll su=0,su2=0; for(int i=0;i<a+b;i++) if(!H.count(i)){int s=i>=a,u=s?i-a:i;num.push_back({s,u});su+=u;su2+=u*u;}
    int nl=0; for(auto&p:num) nl+=!p.first; int nh=num.size()-nl; if(abs(nl-nh)>1) {t--;continue;}
    pat++; bool any=false,poss=false; ll E=2*su-sz;
    for(size_t i=0;i<num.size();i++)for(size_t j=i+1;j<num.size();j++){ int si=num[i].first,sj=num[j].first; 
      if(nl==nh? si==sj : !(si==sj && si==(nh>nl))) continue; ll e=num[i].second,f=num[j].second; if(e+f!=E) continue; ll S=4*su2-2*e*e-2*f*f-sz2; if(S<odd) continue; poss=true;
      memset(need,0,sizeof need); for(auto&p:num) need[p.first][p.second]=2; need[si][e]=1;need[sj][f]=1; for(int k=0;k<128;k++)par[k]=k; nodes=0;
      // profile W(k) = sum of k smallest places - k cheapest edge ends at each side; must be >= 0 for all k
      vector<int> dl,dh; for(int u=0;u<64;u++){for(int q=0;q<need[0][u];q++)dl.push_back(u);for(int q=0;q<need[1][u];q++)dh.push_back(u);} ll W=0,mn=1e9; int zeros=0; for(size_t k=0;k<pl.size();k++){W+=pl[k]-dl[k]-dh[k]; mn=min(mn,W); if(!W&&k+1<pl.size())zeros++;}
      if(mn<0){neg++; if(verb&&rec(0)) negyes++; continue;} bool ok=rec(0); tot++;
      if(nodes>cap){unk++;continue;} int key=min<int>(9,10*zeros/(int)pl.size()); byS[key][ok]++; if(ok){yes++;any=true;} else if(fails.size()<4&&zeros*4<m){ string s="  no: low/high holes"; for(int h:H)s+=(h<a?" L":" H")+to_string(h<a?h:h-a); s+=" place holes";for(int q:Q)s+=" "+to_string(q); s+=" ends "+to_string(e)+","+to_string(f)+" S="+to_string(S); fails.push_back(s);} }
    patposs+=poss; patany+=any; }
  printf("%d+%d numbers, %d number holes, %d place holes: %lld patterns, rules allow some ends in %lld, filled for some ends %lld; end pairs allowed %lld, filled %lld, not decided %lld; excluded by slack<0: %lld (filled all the same: %lld)\n",a,b,hn,hp,pat,patposs,patany,tot,yes,unk,neg,negyes);
  printf("   slack>=0 everywhere; by tenth of levels with slack 0: "); for(auto&k:byS) printf("%d:%d/%d ",k.first,k.second[1],k.second[0]+k.second[1]); puts(""); for(auto&s:fails) puts(s.c_str()); }
