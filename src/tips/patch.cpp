// SUPERSEDED by cp.py and table.py: the patches found here are accidents of one size (WRITEUP.md, dead ends).
// patch K t cap tip lo-hi [lo-hi ...] : block (K,t).  Start from the nested pairs i + j = s, s = 2K+2t+1, even one next to q.
// Cut the pairs whose lower end i lies in one of the ranges, and fill the hole by search (exact if the cap is not reached).
// No pair may join the centre to the top (it would spoil the tip near s/3).  tip=1: the tip that comes off alone is demanded among the patch legs.
// Prints the patch legs x-y.
#include <bits/stdc++.h>
using namespace std; int K,t,M,sg,wantTip; long long cap,nodes; vector<char> freeS,freeL; vector<int> role,mate; int need,nx; mt19937 rg(7); vector<int> Ls; vector<pair<int,int>> bg;
bool off(int x,int y,const vector<pair<int,int>>&v){int d=abs(x-y);for(auto&p:v){int u=p.first,w=p.second;if(u==x&&w==y)continue;if((u>d)!=(u>y))return false;int a=min(u,w),b=max(u,w);if((b-a>d)!=(a<y&&y<b))return false;}return (x>d)==(x>y);}
bool fin(){if(!wantTip)return true;auto v=bg;vector<pair<int,int>>p;for(int s=t+1;s<=t+M;s++)if(role[s]==1&&freeS[s]){p.push_back({s,mate[s]});}for(auto&q:p)v.push_back(q);for(auto&q:p)if(off(q.first,q.second,v))return true;return false;}
int TY=0,TD=0; inline bool okx(int u){return !TY||u==TY+TD||((u>TD)==(u>TY));} inline bool okp(int i,int j){return !TY||(i==TY||j==TY)||((j-i>TD)==(i<TY&&TY<j));}
bool rec(size_t p){ if(++nodes>cap||nx>need||nx+(int)(Ls.size()-p)<need)return false; if(p==Ls.size())return fin(); int L=Ls[p];
 bool sl=L>t&&freeS[L]; int old=sl?role[L]:0; int o=rg()&1;
 for(int z=0;z<2;z++){ if((z^o)==0){ if(!sl||role[L]==2||!okx(L))continue; role[L]=1;nx++;if(rec(p+1))return true;nx--;role[L]=old;}
  else { if(sl&&role[L]==1)continue; if(sl)role[L]=2; vector<array<int,2>>c;
   for(int i=t+1;i+L<=t+M;i++){int j=i+L;if(!freeS[i]||!freeS[j]||mate[i]||mate[j])continue; if(i>.42*sg&&L>.25*sg)continue; if(!okp(i,j)||(TY&&(i==TY||j==TY)!=(L==TD)))continue; if(TY&&L==TD&&(i!=TY))continue;
    for(int w=0;w<2;w++){int x=w?j:i,y=w?i:j;if(role[x]==2||role[y]==1||(TY&&L==TD&&y!=TY))continue;c.push_back({x,y});}}
   shuffle(c.begin(),c.end(),rg);
   for(auto&q:c){int x=q[0],y=q[1],rx=role[x],ry=role[y];role[x]=1;role[y]=2;mate[x]=y;mate[y]=x;if(rec(p+1))return true;mate[x]=mate[y]=0;role[x]=rx;role[y]=ry;if(nodes>cap)break;}
   if(sl)role[L]=old;}
  if(nodes>cap)return false;}
 return false;}
int main(int a,char**v){K=atoi(v[1]);t=atoi(v[2]);cap=atoll(v[3]);wantTip=atoi(v[4]);M=2*K;sg=2*K+2*t+1;if(getenv("TIPY")){TY=atoi(getenv("TIPY"));TD=atoi(getenv("TIPD"));}
 vector<pair<int,int>>R;for(int i=5;i<a;i++){int p,q;if(sscanf(v[i],"%d-%d",&p,&q)==2)R.push_back({p,q});}
 freeS.assign(t+M+2,0);freeL.assign(M+1,1);role.assign(t+M+2,0);mate.assign(t+M+2,0);
 for(int i=t+1;i<sg-i;i++){int j=sg-i;bool cut=false;for(auto&r:R)cut|=i>=r.first&&i<=r.second;
  if(cut)freeS[i]=freeS[j]=1;else{int x=i%2?j:i;if(x>M||j-i>M||!freeL[x]||!freeL[j-i]){printf("background clash\n");return 2;}freeL[x]=0;freeL[j-i]=0;bg.push_back({x,sg-x});}}
 need=0;for(int s=t+1;s<=t+M;s++)need+=freeS[s];need/=2;for(int L=M;L>=1;L--)if(freeL[L])Ls.push_back(L);
 auto init=[&]{for(int s=t+1;s<=t+M;s++){mate[s]=0;role[s]=freeS[s]&&(s>M||!freeL[s])?2:0;}};
 bool ok=false,ex=false;long long c=cap;for(int r=0;r<8&&!ok&&!ex;r++){init();nodes=0;nx=0;cap=c/8;ok=rec(0);ex=!ok&&nodes<=cap;}
 printf("K=%d t=%d need=%d %s",K,t,need,ok?"OK":ex?"none":"cap");if(ok)for(int s=t+1;s<=t+M;s++)if(role[s]==1)printf(" %d-%d",s,mate[s]);puts("");return !ok;}
