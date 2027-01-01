// Step 7: the last rows. Anchors a, free numbers x, free lengths d (local): find a one-to-one x<->a with {|x-a|} = the lengths.
// Numbers are exchanged among two or three anchors; each missing length has a weight that grows while no exchange helps
// (a "breakout" local search). Exact, or it says how many lengths are missing.
// Reads: k seed limit_seconds, then a, x (in the order of the first try), d.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std;
int main(){
  int k; unsigned seed; double lim; if(scanf("%d %u %lf",&k,&seed,&lim)!=3) return 1;
  vector<int> a(k),x(k),d(k); for(int&v:a) if(scanf("%d",&v)!=1) return 1; for(int&v:x) if(scanf("%d",&v)!=1) return 1; for(int&v:d) if(scanf("%d",&v)!=1) return 1;
  int M=1; for(int v:a) M=max(M,v+1); for(int v:x) M=max(M,v+1); for(int v:d) M=max(M,v+1);
  mt19937 g(seed);
  vector<int> want(M,0),cnt(M,0),anchor(M,-1),holder(M,-1),miss,at(M,-1); vector<long long> w(M,1), tabu(k,0);
  for(int v:d) want[v]=1; for(int i=0;i<k;i++){anchor[a[i]]=i; holder[x[i]]=i; cnt[abs(x[i]-a[i])]++;}
  for(int v:d) if(!cnt[v]){at[v]=miss.size(); miss.push_back(v);}
  auto ch=[&](int l,int s){ cnt[l]+=s; if(!want[l]) return; if(cnt[l]==0){at[l]=miss.size(); miss.push_back(l);} else if(at[l]>=0){int b=miss.back(); miss[at[l]]=b; at[b]=at[l]; miss.pop_back(); at[l]=-1;} };
  // change of the weighted cost when the rows with lengths old[] get lengths nw[]
  auto delta=[&](const int*o,const int*n,int m){ long long c=0; for(int q=0;q<m;q++){ if(--cnt[o[q]]==0 && want[o[q]]) c+=w[o[q]]; } for(int q=0;q<m;q++){ if(cnt[n[q]]++==0 && want[n[q]]) c-=w[n[q]]; }
    for(int q=0;q<m;q++){ cnt[o[q]]++; cnt[n[q]]--; } return c; };
  long long it=0; size_t best=k+1; auto t0=chrono::steady_clock::now();
  while(!miss.empty()){
    it++;
    if((it&255)==0 && chrono::duration<double>(chrono::steady_clock::now()-t0).count()>lim) break;
    int t=miss[g()%miss.size()];
    long long bd=1LL<<60; int bi=-1,bj=-1,bm=-1,bv=0,ties=0;
    auto offer=[&](long long c,int i,int j,int m,int v){ if(tabu[i]>it) c+=1+w[t]/2; if(c<bd){bd=c;ties=1;bi=i;bj=j;bm=m;bv=v;} else if(c==bd && g()%++ties==0){bi=i;bj=j;bm=m;bv=v;} };
    int off=g()%k, seen=0, cap=(g()%8==0)?k:256;
    for(int q=0;q<k && seen<cap;q++){ int i=(q+off)%k;
      for(int sg=-1;sg<=1;sg+=2){ int v=a[i]+sg*t; if(v<0||v>=M) continue; int j=holder[v]; if(j<0||j==i) continue; seen++;
        int li=abs(x[i]-a[i]), lj=abs(x[j]-a[j]); int o[3]={li,lj,0}, n[3]={t,abs(x[i]-a[j]),0}; offer(delta(o,n,2),i,j,-1,v);
        int Ls[4]={li,lj,miss[g()%miss.size()],miss[g()%miss.size()]};
        for(int r=0;r<4;r++){ int L=Ls[r]; for(int s=-1;s<=1;s+=2){ int am=x[i]+s*L; if(am<0||am>=M) continue; int m=anchor[am]; if(m<0||m==i||m==j) continue;
          int o3[3]={li,lj,abs(x[m]-a[m])}, n3[3]={t,abs(x[m]-a[j]),L}; offer(delta(o3,n3,3),i,j,m,v); } } }
      if(bd<0 && seen>16) break; }
    if(bd>=0 && miss.size()<40){   // exchange of four: i takes v (length t), j's number comes from a fourth anchor
      bool done=false;
      for(int q=0;q<k && !done;q++){ int i=(q+off)%k; for(int sg=-1;sg<=1 && !done;sg+=2){ int v=a[i]+sg*t; if(v<0||v>=M) continue; int j=holder[v]; if(j<0||j==i) continue;
        vector<int> S=miss; S.push_back(abs(x[i]-a[i])); S.push_back(abs(x[j]-a[j]));
        for(int r=0;r<14 && !done;r++){ int L1=S[(r<2)?S.size()-1-r:g()%S.size()]; int am=x[i]+((g()&1)?L1:-L1); if(am<0||am>=M) continue; int m=anchor[am]; if(m<0||m==i||m==j) continue;
          for(int r2=0;r2<14 && !done;r2++){ int L2=(g()&1)?abs(x[m]-a[m]):S[g()%S.size()]; int xn=a[j]+((g()&1)?L2:-L2); if(xn<0||xn>=M) continue; int nn=holder[xn]; if(nn<0||nn==i||nn==j||nn==m) continue;
            int o4[4]={abs(x[i]-a[i]),abs(x[j]-a[j]),abs(x[m]-a[m]),abs(x[nn]-a[nn])}, n4[4]={t,L2,L1,abs(x[m]-a[nn])};
            if(delta(o4,n4,4)<0){ int xi=x[i], xm=x[m]; x[i]=v; x[m]=xi; x[nn]=xm; x[j]=xn; holder[v]=i; holder[xi]=m; holder[xm]=nn; holder[xn]=j;
              for(int u=0;u<4;u++) ch(o4[u],-1); for(int u=0;u<4;u++) ch(n4[u],1); tabu[i]=it+5; tabu[j]=it+5; done=true; } } } } }
      if(done){ if(miss.size()<best) best=miss.size(); continue; } }
    if(bd>=0){ for(int l:miss) w[l]++; if(bi<0 || (bd>0 && g()%4)) continue; }
    int i=bi,j=bj,m=bm,v=bv;
    if(m<0){ int li=abs(x[i]-a[i]), lj=abs(x[j]-a[j]); int xi=x[i]; x[i]=v; x[j]=xi; holder[v]=i; holder[xi]=j; ch(li,-1); ch(lj,-1); ch(abs(x[i]-a[i]),1); ch(abs(x[j]-a[j]),1); }
    else { int li=abs(x[i]-a[i]), lj=abs(x[j]-a[j]), lm=abs(x[m]-a[m]), xi=x[i], xm=x[m]; x[i]=v; x[m]=xi; x[j]=xm; holder[v]=i; holder[xi]=m; holder[xm]=j;
      ch(li,-1); ch(lj,-1); ch(lm,-1); ch(abs(x[i]-a[i]),1); ch(abs(x[j]-a[j]),1); ch(abs(x[m]-a[m]),1); tabu[m]=it+5+g()%10; }
    tabu[i]=it+5+g()%10; tabu[j]=it+5+g()%10;
    if(miss.size()<best) best=miss.size();
  }
  fprintf(stderr,"match: k=%d steps %lld missing %zu (fewest %zu) time %.1f\n",k,it,miss.size(),miss.empty()?0:best,chrono::duration<double>(chrono::steady_clock::now()-t0).count());
  printf("%zu\n",miss.size()); for(int v:x) printf("%d\n",v);
}
