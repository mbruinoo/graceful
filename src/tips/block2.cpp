// block2 Kmin Kmax tmax nodecap : K legs of 2 nodes on q.  q on slot 0, slots 1..t taken, free slots t+1..t+2K, lengths 1..2K.
// For each (K,t): 'y' a filling exists, and with a tip that comes off alone; 'g' only fillings without such a tip found; '.' none (exact); '?' cap reached.
// With env SHOW=1 prints one filling (pairs first,tip), the tip that comes off alone first.
#include <bits/stdc++.h>
using namespace std;
int K,t,M; long long cap,nodes; int role[200],mate[200]; bool wantTip,foundAny; vector<pair<int,int>> sol; mt19937 rg(1);
bool tipok(){ // tip y with arc length d, first node x: longer arcs over y, shorter not
 for(int s=t+1;s<=t+M;s++) if(role[s]==2){int y=s,x=mate[s],d=abs(x-y);bool ok=true;
  for(int u=t+1;u<=t+M&&ok;u++) if(role[u]==1){ // arc 0-u
    bool over=u>y; if(u!=y){ if((u>d)!=over) ok=false; }
    if(u!=x&&ok){int v=mate[u];int a=min(u,v),b=max(u,v),l=b-a;bool ov=a<y&&y<b;if((l>d)!=ov)ok=false;}}
  if(ok){sol.clear();sol.push_back({x,y});for(int u=t+1;u<=t+M;u++)if(role[u]==1&&u!=x)sol.push_back({u,mate[u]});return true;}}
 return false;}
int nx; // arcs q-x so far: exactly K are wanted (else some leg has 1 node)
bool rec(int L){ if(++nodes>cap||nx>K||nx+L<K) return false;
 if(L==0){ foundAny=true; if(!wantTip){sol.clear();for(int u=t+1;u<=t+M;u++)if(role[u]==1)sol.push_back({u,mate[u]});return true;} return tipok(); }
 // slot L as first node?
 bool canX = L>t && role[L]!=2, canP = L<=t || role[L]!=1;
 int old = L>t?role[L]:0; int ord=rg()&1;
 for(int z=0;z<2;z++){
  if((z^ord)==0){ if(!canX) continue; role[L]=1; nx++; if(rec(L-1)) return true; nx--; role[L]=old; }
  else { if(!canP) continue; if(L>t) role[L]=2;
   vector<array<int,2>> c; for(int i=t+1;i+L<=t+M;i++){int j=i+L; if(mate[i]||mate[j]) continue;
     // a slot already passed (slot number > L) has its role fixed; slots > 2K are tips
     for(int w=0;w<2;w++){int x=w?j:i,y=w?i:j; if(x>M||role[x]==2||role[y]==1) continue; c.push_back({x,y});}}
   shuffle(c.begin(),c.end(),rg);
   for(auto&p:c){int rx=role[p[0]],ry=role[p[1]];role[p[0]]=1;role[p[1]]=2;mate[p[0]]=p[1];mate[p[1]]=p[0];
     if(rec(L-1)) return true; mate[p[0]]=mate[p[1]]=0;role[p[0]]=rx;role[p[1]]=ry; if(nodes>cap) break;}
   if(L>t) role[L]=old; }
  if(nodes>cap) return false; }
 return false;}
int solve(bool tip,long long c){wantTip=tip;foundAny=false;bool capped=false;
 for(int r=0;r<(c>200000?6:1);r++){nodes=0;nx=0;cap=r<5&&c>200000?c/20:c;memset(role,0,sizeof role);memset(mate,0,sizeof mate);for(int s=M+1;s<=t+M;s++)role[s]=2;
  if(rec(M))return 1; if(nodes<=cap)return 0;} return -1;}
int main(int a,char**v){int k0=atoi(v[1]),k1=atoi(v[2]),tm=atoi(v[3]);long long c=atoll(v[4]);bool sh=getenv("SHOW");
 for(K=k0;K<=k1;K++){M=2*K;string s;for(t=0;t<=min(tm,K+1);t++){int r=solve(true,c);char q=r==1?'y':'?';if(r==0)q=foundAny?'g':'.';if(r==-1&&foundAny)q='G';s+=q;
   if(sh&&r==1){printf("K=%d t=%d:",K,t);for(auto&p:sol)printf(" %d-%d",p.first,p.second);puts("");}}
  printf("K=%2d  t=0..: %s\n",K,s.c_str());fflush(stdout);}}
