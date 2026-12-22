// Referee D, own code. Every graceful line on n nodes (all choices of one bracket per length that give a tree), each read from slot 0.
// Checks per line, from the definitions: referee B step 1 (identity), step 2 (sum delta^2 <= sum e^2, long double), final bound
// N^2 <= Q^2(6(l-1)N+7); referee A step 1 (missing + sum e_j <= C), step 2, step 4; leaves >= rule (coefficients on the command line).
// Also prints for each n the least longest cycle over lines of named families (rooted canonical form).  usage: enum n
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef long double ld;
int n,N; int L[32],uf[32]; ll cnt=0,badI=0,bad2=0,bad3=0,badA1=0,badA2=0,badA4=0,badR=0,badF=0; map<string,int> best; 
int maxe=0; double minslack=1e9; int fewest[32];
vector<int> adj[32]; ld H(int q){ld s=0;for(int i=1;i<=q;i++)s+=1.0L/i;return s;}
int Q[]={0,2,4,10,22,52,106,232,472,976,1966,4012,8032,16222,32476,65206,130486};
string canon(int x,int p){vector<string>c;for(int y:adj[x])if(y!=p)c.push_back(canon(y,x));sort(c.begin(),c.end());string s="(";for(auto&t:c)s+=t;return s+")";}
void line(){
  cnt++; for(int i=0;i<=N;i++)adj[i].clear(); for(int d=1;d<=N;d++){adj[L[d]].push_back(L[d]+d);adj[L[d]+d].push_back(L[d]);}
  int par[32]; vector<int>q{0}; par[0]=-1; for(size_t i=0;i<q.size();i++)for(int y:adj[q[i]])if(y!=par[q[i]]){par[y]=q[i];q.push_back(y);}
  int deg[32],lv=0,mxd=0; for(int i=0;i<=N;i++){deg[i]=adj[i].size();lv+=deg[i]==1;mxd=max(mxd,deg[i]);}
  ll A=0,B=(ll)N*(N+1); for(int d=1;d<=N;d++){ll e=2*L[d]+d-N;A+=e*e; if(mxd<=2)maxe=max<int>(maxe,llabs(e));} for(int i=0;i<=N;i++)B+=(ll)(deg[i]-2)*(2*i-N)*(2*i-N); badI+=2*A!=B;
  int pi[32]; bool seen[32]={0}; int lon=0; ld S=0; for(int c=1;c<=N;c++)pi[c]=abs(c-par[c]);
  for(int c=1;c<=N;c++)if(!seen[c]){vector<int>z;for(int x=c;!seen[x];x=pi[x]){seen[x]=1;z.push_back(x);} lon=max<int>(lon,z.size());
    ld a=1,b=0; for(int x:z){int s=x>=par[x]?1:-1; ld a2=2*s*a,b2=s*(2*b-N);a=a2;b=b2;} ld y=b/(1-a); if(y<-1e-9||y>N+1e-9)bad2++;
    for(int x:z){int s=x>=par[x]?1:-1;S+=(x-y)*(x-y);y=s*(2*y-N);}}
  if(S>A+1e-6)bad2++;
  ll q2=(ll)Q[lon]*Q[lon]; if((ll)N*N>q2*(6LL*(lv-1)*N+7))bad3++; if(n>q2*6*(lv-1)+2)bad3++;
  fewest[lon]=min(fewest[lon],lv);
  // --- referee A
  int J=(N-1)/2; int m=0; for(int i=1;i<=N;i++)m+=max(0,deg[i]-2); ld C=3*H(deg[0]-1)+3*H(deg[N]-1)+m, miss=0,se=0;
  int lo[32]={0}; bool nl[32]={0}; ld ej[32]={0};
  for(int d=1;d<=N;d++){int j=N-d,x=L[d],w=x+d,y=N-w; if(j>=1&&j<=J){lo[x]++;lo[w]++; if(x&&y){ej[j]=1.0L/x+1.0L/y-4.0L/j;se+=ej[j];}} else {nl[x]=nl[w]=1;}}
  for(int i=1;i<=J;i++){miss+=(ld)(max(2,deg[i])-lo[i])/i;miss+=(ld)(max(2,deg[N-i])-lo[N-i])/i;}
  if(miss+se>C+1e-12)badA1++; minslack=min<double>(minslack,C-miss-se);
  ld bw=0; bool bad[32]={0}; int F[32]={0}; for(int i=1;i<=J;i++){bad[i]=nl[N-i]||par[N-i]==0; if(bad[i])bw+=1.0L/i; else {F[i]=i+par[N-i]; if(F[i]>J||par[N-i]<1||pi[N-i]!=N-F[i])badF++; if(1.0L/i>4.0L/F[i]+ej[F[i]]+1e-12)badA4++;}}
  if(bw>4*C/3+1e-12)badA2++;
  string s=canon(0,-1); auto it=best.find(s); if(it==best.end())best[s]=lon; else it->second=min(it->second,lon);
}
int fnd(int x){while(uf[x]!=x)x=uf[x];return x;}
void rec(int d){ if(!d){line();return;} for(int a=0;a+d<=N;a++){int x=fnd(a),y=fnd(a+d); if(x==y)continue; uf[x]=y;L[d]=a;rec(d-1);uf[x]=x;} }
string fam(vector<vector<int>>&t,int v){for(int i=0;i<=N;i++)adj[i]=t[i];return canon(v,-1);}
int main(int c,char**v){n=atoi(v[1]);N=n-1;fill(fewest,fewest+32,99);for(int i=0;i<=N;i++)uf[i]=i;rec(N);
 printf("n %d lines %lld (T,v) %zu | bad: identity %lld step2 %lld final %lld | A step1 %lld bad-weight %lld F %lld step4 %lld least slack %.3f | paths: largest |u+w-N| %d\n",n,cnt,best.size(),badI,bad2,bad3,badA1,badA2,badF,badA4,minslack,maxe);
 printf("  fewest leaves by longest cycle:");for(int k=1;k<=N;k++)if(fewest[k]<99)printf(" %d:%d",k,fewest[k]);puts("");
 auto E=[&](vector<vector<int>>&t,int a,int b){t[a].push_back(b);t[b].push_back(a);};
 auto spider=[&](vector<int>l){vector<vector<int>>t(n);int z=1;for(int q:l){int p=0;while(q--){E(t,p,z);p=z++;}}if(z!=n)return -1;auto it=best.find(fam(t,0));return it==best.end()?-2:it->second;};
 printf("  path v=1,2,..:");for(int a=1;a<=N/2;a++)printf(" %d",spider({a,N-a}));
 printf(" | end %d",spider({N})); if(N>3)printf(" | 2 leaves+leg %d",spider({1,1,N-2})); if(N>4)printf(" | 3 leaves+leg %d",spider({1,1,1,N-3})); if(N%3==0)printf(" | three equal %d",spider({N/3,N/3,N/3})); if(N%3==0&&N>3)printf(" | 1,a,2a.. %d",spider({1,(N-1)/3,N-1-(N-1)/3}));
 for(int q:{1,3,5}){ // caterpillar: spine grows left to right, a leaf on inner spine nodes q-apart; try to match by exact size
   vector<vector<int>>t(n);int z=1,sp=0,k=0;while(z<n){int s=z++;E(t,sp,s);sp=s;k++;if(k%q==0&&z<n-1){int l=z++;E(t,sp,l);}}
   int md=0,w=0;for(auto&a:t)md=max<int>(md,a.size());for(int x=0;x<n;x++)if((int)t[x].size()==md){auto it=best.find(fam(t,x));w=max(w,it==best.end()?99:it->second);}printf(" | cat%d(maxdeg %d) %d",q,md,w);}
 puts("");}
