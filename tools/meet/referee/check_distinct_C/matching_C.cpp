// Referee C: the matching lemma of distinct_B par. 3 run as written: 3r copies, new triples, bites, a coin that makes survival exact.
// F: classes of N points, triples (a, a+t, a+2t) mod N for a random irregular subset; pairs lie in one triple (P=1).
// Asked: exact regularity and pair count after padding; P(v matched by F) against deg(v)/Delta; no triple favoured.
#include <bits/stdc++.h>
using namespace std; mt19937_64 rng(7); double U(){return (rng()>>11)*0x1.0p-53;}
int main(int c,char**v){ int N=atoi(v[1]),Dmax=atoi(v[2]),runs=atoi(v[3]); double eps=atof(v[4]),stop=atof(v[5]);
  vector<array<int,3>> F; for(int a=0;a<N;a++){double keep=.25+.75*a/(N-1); for(int t=1;t<=Dmax;t++)if(U()<keep)F.push_back({a,N+(a+t)%N,2*N+(a+2*t)%N});}
  int V=3*N; vector<int> dg(V,0); for(auto&f:F)for(int x:f)dg[x]++; int D=*max_element(dg.begin(),dg.end()); int r=(D%2)?D+2:D+1; 
  vector<array<int,3>> T; for(int k=0;k<3*r;k++)for(auto&f:F)T.push_back({f[0]*3*r+k,f[1]*3*r+k,f[2]*3*r+k}); size_t nF=T.size();
  for(int x=0;x<V;x++)for(int z=0;z<r;z++)for(int t=1;t<=D-dg[x];t++)T.push_back({x*3*r+z,x*3*r+r+(z+t)%r,x*3*r+2*r+(z+2*t)%r});
  int W=V*3*r; {vector<int> d(W,0); for(auto&t:T)for(int x:t)d[x]++; for(int x:d)if(x!=D){puts("NOT REGULAR");return 1;}
    vector<unsigned long long> pr; for(auto&t:T)for(int i=0;i<3;i++){unsigned long long a=min(t[i],t[(i+1)%3]),b=max(t[i],t[(i+1)%3]);pr.push_back(a*W+b);} sort(pr.begin(),pr.end()); if(adjacent_find(pr.begin(),pr.end())!=pr.end()){puts("PAIR TWICE");return 1;}}
  printf("N=%d Delta=%d r=%d points=%d triples=%zu regular, every pair in at most one triple; eps=%.2f\n",N,D,r,W,T.size(),eps);
  vector<double> mv(V,0); vector<int> mt(F.size(),0); double miss=0; 
  for(int R=0;R<runs;R++){ vector<char> live(W,1); vector<int> al(T.size()); iota(al.begin(),al.end(),0); double p=1; 
    while(p>stop){ double Di=p*p*D; vector<int> dl(W,0),hit(W,0),sel; for(int t:al)for(int x:T[t])dl[x]++; double dmax=0; 
      for(int x=0;x<W;x++)if(live[x])dmax=max(dmax,dl[x]/Di-1); double s=1-eps*(1+dmax); double q=min(1.0,eps/Di);
      for(int t:al)if(U()<q){sel.push_back(t);for(int x:T[t])hit[x]++;}
      for(int t:sel){auto&z=T[t]; if(hit[z[0]]==1&&hit[z[1]]==1&&hit[z[2]]==1&&t<(int)nF){int f=t%F.size();mt[f]++;for(int x:F[f])mv[x]++;}}
      for(int x=0;x<W;x++)if(live[x]){ if(hit[x])live[x]=0; else {double esc=pow(1-q,dl[x]); if(U()>s/esc)live[x]=0;} }
      vector<int> nl; for(int t:al)if(live[T[t][0]]&&live[T[t][1]]&&live[T[t][2]])nl.push_back(t); al.swap(nl); p*=s; } 
    int a=0; for(char x:live)a+=x; miss+=(double)a/W; }
  double nn=(double)runs*3*r; double worst=9,sum=0; for(int x=0;x<V;x++){double e=mv[x]/nn-(double)dg[x]/D; worst=min(worst,e);sum+=e/V;}
  long tot=0; int mx=0; for(int z:mt){tot+=z;mx=max(mx,z);} double mean=(double)tot/F.size()/nn*D; 
  printf("P(v matched by F) - deg(v)/Delta: mean %.3f, worst %.3f, promised at least -C*eta with (P/Delta)^(1/3)=%.3f, eps=%.3f\n",sum,worst,cbrt(1.0/D),eps);
  printf("Delta*P(a given triple is matched): mean %.3f, largest %.3f (sampling error about %.3f); promised at most 1+C*eta.\n",mean,mx/nn*D,sqrt(D/nn)); (void)miss; printf("share alive at the end %.3f\n",miss/runs); }
