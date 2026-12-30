// Referee A: the matching lemma at its own constants, G = Z_p (p prime), patterns = index-r subgroup (sparse).
// usage: lemma p r seed mode(ok|fewsupply|subgroupZ) 
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int main(int ac,char**av){
  ll p=atoll(av[1]); int r=atoi(av[2]); mt19937_64 rng(atoi(av[3])); string mode=av[4];
  // demands: M=1, a_y,b_l in {1,2}; half of each are 2, on random (or clustered) places
  vector<int>a(p,1),b(p,1); ll extra=p/2; 
  for(ll y=0;y<extra;y++){a[y]=2; b[p-1-y]=2;} if(rng()&1){shuffle(a.begin(),a.end(),rng);shuffle(b.begin(),b.end(),rng);}
  ll d=p+extra, M=1; ll lam=2*(ll)ceil(log((double)M*p)/log(5.0))+4;
  // support
  ll gen=2; auto pw=[&](ll b_,ll e){ll o=1;while(e){if(e&1)o=(__int128)o*b_%p;b_=(__int128)b_*b_%p;e>>=1;}return o;};
  vector<ll>fac;{ll m=p-1;for(ll q=2;q*q<=m;q++)if(m%q==0){fac.push_back(q);while(m%q==0)m/=q;}if(m>1)fac.push_back(m);}
  for(;;gen++){bool ok=1;for(ll q:fac)if(pw(gen,(p-1)/q)==1)ok=0;if(ok)break;}
  vector<char>sup(p,0); ll h=pw(gen,r),v=1; ll ns=(p-1)/r; for(ll t=0;t<ns;t++){sup[v]=1;v=v*h%p;}
  double spreadBound=(1+(r-1)*sqrt((double)p))/(p-1);   // Gauss periods
  ll Qneed=100*(d+lam*p); ll cz=(Qneed+ns-1)/ns; if(mode=="fewsupply")cz=(d/ns)/2+1;
  if(mode=="ok" && spreadBound>0.01){puts("spread not met");return 1;}
  vector<ll>use(p,0); vector<int>fa(a.begin(),a.end()),fl(b.begin(),b.end()); vector<vector<int>>pl(p); // partners of l
  vector<int>freeY,freeL; for(ll y=0;y<p;y++){freeY.push_back(y);freeL.push_back(y);} shuffle(freeL.begin(),freeL.end(),rng);
  vector<int>prevL(p,-1),prevY(p,-1),seenY(p,0),seenL(p,0),unv; int stamp=0; ll done=0,maxj=0; vector<ll>hist(64,0);
  auto open=[&](ll z){return sup[z]&&use[z]<=cz-(mode=="fewsupply"?1:lam);};
  while(done<d){
    while(!fa[freeY.back()])freeY.pop_back(); int y0=freeY.back();
    stamp++; vector<int>q{y0};seenY[y0]=stamp;prevY[y0]=-1; int end=-1; bool init=0; size_t qi=0; vector<int>touched;
    while(qi<q.size()&&end<0){int y=q[qi++];
      // free l first
      size_t lim=min<size_t>(freeL.size(),2000000);
      for(size_t t=0;t<lim;){int l=freeL[t]; if(!fl[l]){freeL[t]=freeL.back();freeL.pop_back();lim=min(lim,freeL.size());continue;} if(open((y-l+p)%p)){prevL[l]=y;end=l;break;} t++;}
      if(end>=0)break;
      if(!init){unv.resize(p);iota(unv.begin(),unv.end(),0);shuffle(unv.begin(),unv.end(),rng);init=1;}
      for(size_t t=0;t<unv.size();){int l=unv[t]; if(!open((y-l+p)%p)){t++;continue;} prevL[l]=y;unv[t]=unv.back();unv.pop_back();
        for(int y2:pl[l])if(seenY[y2]!=stamp){seenY[y2]=stamp;prevY[y2]=l;q.push_back(y2);} 
        if(q.size()>3000)break; }
    }
    if(end<0){printf("FAIL no augmenting path after %lld of %lld (%s)\n",done,d,mode.c_str());return 0;}
    int l=end,j=0; for(;;){int y=prevL[l];ll z=(y-l+p)%p; pl[l].push_back(y);use[z]++;j++; if(y==y0){fa[y]--;break;} int l2=prevY[y]; pl[l2].erase(find(pl[l2].begin(),pl[l2].end(),y));use[(y-l2+p)%p]--; l=l2;}
    fl[end]--;done++;hist[min(j,63)]++;maxj=max<ll>(maxj,j);
  }
  ll bad=0,mx=0;for(ll z=0;z<p;z++){if(use[z]>cz||(use[z]&&!sup[z]))bad++;mx=max(mx,use[z]);}
  vector<int>ca(p,0),cb(p,0);for(ll x=0;x<p;x++)for(int y:pl[x]){ca[y]++;cb[x]++;} for(ll x=0;x<p;x++)if(ca[x]!=a[x]||cb[x]!=b[x])bad++;
  printf("OK p=%lld r=%d d=%lld spreadbound=%.4f cap=%lld maxuse=%lld lambda=%lld maxjoins=%lld hist1..4=%lld,%lld,%lld,%lld bad=%lld\n",p,r,d,spreadBound,cz,mx,lam,maxj,hist[1],hist[2],hist[3],hist[4],bad);
}
