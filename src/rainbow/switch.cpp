// Pinned rainbow copies by greedy and by switching, on four hosts that differ in one thing each.
//   alpha : sides on [0,p-1], [0,q-1] (counted away from the gap), colour a+b, all colours 0..n-2 once
//   cycbip: the same colours mod n-1, but the two sides may take ANY numbers of Z_{n-1}  (= alpha without intervals)
//   grace : numbers 0..n-1, colour |i-j|, all of 1..n-1 once
//   harm  : Z_n, colour i+j mod n, all colours but 0 once
//   spare : alpha with SP extra numbers on each side (env SP); the lengths wanted stay 0..n-2
// env T0, T1: first and last temperature of the search (default 0.8, 0.12)
// env ALLK: every number of v's side instead of six
// env DUMP: print the trees, rooted at v, and stop
// env SHOW: print the edges (side,number,side,number) of each finished copy
// env MU: weight of the balance rule in the search, alpha only (0 = off)
// usage: switch host n seed0 trees seconds [mode]   mode: sa | greedy | guided
// One line per (tree,k): host n seed deg(v) side p kfrac k best_missing seconds spread
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
static u64 S=88172645463325252ULL; static inline u64 rn(){S^=S<<13;S^=S>>7;S^=S<<17;return S;}
static inline int ri(int m){return (int)((rn()>>11)%m);} static inline double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
int n; vector<vector<int>> g; vector<int> side_; string host; int M; // M colours in table
int A[2]; // sizes
int f[1024]; int cnt[2048];
inline int col(int u,int w){ int x=f[u],y=f[w];
  if(host[0]=='a') return x+y; if(host[0]=='g') return abs(x-y);
  int m=host[0]=='c'?n-1:n; int c=x+y; return c>=m?c-m:c; }
int H; int SPg=0;
inline int colf(int x,int y){ switch(H){case 0:return x+y; case 1:{int c=x+y;return c>=n-1?c-(n-1):c;} case 2:return x>y?x-y:y-x; default:{int c=x+y;return c>=n?c-n:c;}} }
bool verify(int v,int k){ if(f[v]!=k)return false; set<int> cs; for(int s=0;s<2;s++){}
  set<pair<int,int>> pos; for(int i=0;i<n;i++){int s=(H<2)?side_[i]:0; if(!pos.insert({s,f[i]}).second)return false;
    int lim=H==0?A[side_[i]]+SPg:H==1?n-1:n; if(f[i]<0||f[i]>=lim)return false;}
  for(int u=0;u<n;u++)for(int w:g[u])if(u<w){int c=colf(f[u],f[w]); if(H==0&&c>n-2)return false; if(H==3&&c==0)return false; if(H==2&&c==0)return false; if(!cs.insert(c).second)return false;}
  return (int)cs.size()==n-1; }
int main(int c,char**a){ host=a[1]; n=atoi(a[2]); int s0=atoi(a[3]),T=atoi(a[4]); double lim=atof(a[5]); string mode=c>6?a[6]:"sa";
  H=host=="alpha"?0:host=="spare"?0:host=="cycbip"?1:host=="grace"?2:3; int SP=host=="spare"?atoi(getenv("SP")):0; double MU=getenv("MU")&&host=="alpha"?atof(getenv("MU")):0;
  for(int t=0;t<T;t++){ S=88172645463325252ULL^((u64)(s0+t)*0x9E3779B97F4A7C15ULL); for(int i=0;i<20;i++)rn();
    g.assign(n,{}); side_.assign(n,0); vector<int> open={0};
    for(int i=1;i<n;i++){int j=ri(open.size());int u=open[j]; g[u].push_back(i);g[i].push_back(u); side_[i]=1-side_[u]; if(g[u].size()==3){open[j]=open.back();open.pop_back();} open.push_back(i);}
    A[0]=A[1]=0; for(int i=0;i<n;i++)A[side_[i]]++;
    int v=ri(n); if(getenv("DUMP")){function<string(int,int)> P=[&](int u,int q){string r="(";for(int w:g[u])if(w!=q)r+=P(w,u);return r+")";};printf("%d %s\n",s0+t,P(v,-1).c_str());continue;} int L=H==0?A[side_[v]]+SP:H==1?n-1:n;
    double fr[6]={0,-1,0.25,0.5,0.75,1};
    bool all=getenv("ALLK"); for(int kk=0;kk<(all?L:6);kk++){ double frk=all?kk/(double)(L-1):fr[kk]; int k=all?kk:frk<0?1:(int)round(frk*(L-1));
      auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
      int best=1e9; double spread=-1;
      if(mode!="sa"){ // greedy: 200 tries, report best number of unplaced nodes and the mean
        double sum=0; int R=200; vector<int> ord={v},par(n,-1); for(int i=0;i<(int)ord.size();i++)for(int w:g[ord[i]])if(w!=par[ord[i]]){par[w]=ord[i];ord.push_back(w);}
        for(int r=0;r<R;r++){ vector<vector<char>> used(2,vector<char>(n+1,0)); vector<char> cu(2*n+2,0); if(H==3)cu[0]=1; if(H==2)cu[0]=1;
          fill(f,f+n,-1); f[v]=k; used[H<2?side_[v]:0][k]=1; int placed=1;
          for(int i=1;i<n;i++){int w=ord[i],u=par[w]; if(f[u]<0)continue; int s=H<2?side_[w]:0; int lm=H==0?A[side_[w]]:H==1?n-1:n; vector<int> ok; double bd=1e9;int bx=-1;
            double tgt=H==0?(f[u]+.5)*A[side_[w]]/A[side_[u]]-.5:(n-1-f[u]); 
            for(int x=0;x<lm;x++)if(!used[s][x]&&!cu[colf(f[u],x)]){ok.push_back(x);double d=fabs(x-tgt)+rd()*n*0.05; if(d<bd){bd=d;bx=x;}}
            if(ok.empty())continue; int x=mode=="guided"?bx:ok[ri(ok.size())]; f[w]=x;used[s][x]=1;cu[colf(f[u],x)]=1;placed++;}
          best=min(best,n-placed); sum+=n-placed; }
        printf("%s-%s %d %d %d %d %d %.2f %d %d %.3f %.3f\n",host.c_str(),mode.c_str(),n,s0+t,(int)g[v].size(),side_[v],A[side_[v]],frk,k,best,el(),sum/R/n); continue; }
      bool done=false; int round=0; vector<int> grp[2];
      while(!done&&el()<lim){ round++;
        // start: random numbers; slots owned by "ghost" entries for cycbip spare numbers
        int lm[2]; int G=H<2?2:1; for(int s=0;s<G;s++)lm[s]=H==0?A[s]+SP:H==1?n-1:n;
        static int own[2][1024]; for(int s=0;s<G;s++){ vector<int> p(lm[s]); iota(p.begin(),p.end(),0); for(int i=lm[s]-1;i>0;i--)swap(p[i],p[ri(i+1)]);
          int j=0; for(int x=0;x<lm[s];x++)own[s][x]=-1; for(int i=0;i<n;i++)if(H>=2||side_[i]==s){f[i]=p[j++];own[s][f[i]]=i;} 
          if((H>=2?0:side_[v])==s){int o=own[s][k],pv=f[v]; if(o!=v){own[s][k]=v;f[v]=k;own[s][pv]=o;if(o>=0)f[o]=pv;}} }
        memset(cnt,0,sizeof cnt); if(H>=2)cnt[0]=1; SPg=SP; if(H==0)for(int z=n-1;z<2*n+2;z++)cnt[z]=1; int cost=0; long long B=-(long long)(n-1)*(n-2)/2; for(int u=0;u<n;u++)B+=(long long)g[u].size()*f[u]; for(int u=0;u<n;u++)for(int w:g[u])if(u<w){if(cnt[colf(f[u],f[w])]++)cost++;}
        long long steps=(long long)4000*n*(1LL<<min(round-1,6)); double T0=getenv("T0")?atof(getenv("T0")):0.8,T1=getenv("T1")?atof(getenv("T1")):0.12; double Te=T0,al=pow(T1/T0,1000.0/steps);
        for(long long it=0;it<steps;it++){ if(it%1000==0){Te*=al; if((it&0xffff)<1000&&el()>lim)break;}
          int u=ri(n); if(u==v)continue; int s=H<2?side_[u]:0; int y=ri(lm[s]); int x=f[u]; if(x==y)continue; int w=own[s][y]; if(w==v)continue;
          int d=0; 
          #define REM(z) for(int q:g[z])if(!(z==w&&q==u)){if(--cnt[colf(f[z],f[q])])d--;}
          #define ADD(z) for(int q:g[z])if(!(z==w&&q==u)){if(cnt[colf(f[z],f[q])]++)d++;}
          REM(u) if(w>=0)REM(w)
          f[u]=y; if(w>=0)f[w]=x; ADD(u) if(w>=0)ADD(w)
          long long dB=0; double dd=d; if(MU>0){dB=((long long)g[u].size()-(long long)g[w].size())*(y-x); dd+=MU*(log2(1.+llabs(B+dB))-log2(1.+llabs(B)));}
          if(dd<=0||rd()<exp(-dd/Te)){B+=dB;own[s][y]=u;own[s][x]=w;cost+=d; best=min(best,cost); if(cost==0){done=true;break;}}
          else { REM(u) if(w>=0)REM(w) f[u]=x; if(w>=0)f[w]=y; ADD(u) if(w>=0)ADD(w) } } }
      if(done){ if(!verify(v,k)){fprintf(stderr,"BAD\n");return 1;}
        if(getenv("SHOW")){printf("# v=%d k=%d p=%d q=%d :",v,k,A[0],A[1]);for(int u=0;u<n;u++)for(int w:g[u])if(u<w)printf(" %d,%d,%d,%d",side_[u],f[u],side_[w],f[w]);puts("");}
        if(H==0){double z=0;for(int u=0;u<n;u++)if(!side_[u])for(int w:g[u]){double d=(f[u]-(A[0]-1)/2.)/A[0]-(f[w]-(A[1]-1)/2.)/A[1];z+=d*d;} spread=sqrt(z/(n-1));} }
      printf("%s %d %d %d %d %d %.2f %d %d %.3f %.3f\n",host.c_str(),n,s0+t,(int)g[v].size(),side_[v],A[side_[v]],frk,k,best,el(),spread); fflush(stdout);
    } } }
