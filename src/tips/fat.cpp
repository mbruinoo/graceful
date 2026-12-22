// fat K t cap : enumerate fillings of block (K,t) (legs of 2) and find those that can be fattened: sizes k_g = 1 + e_g, t -> t + e_t.
// Equations (homogeneous in e): an x-cell has the same place among the slots as among the lengths; mid x = mid y +- mid d for every leg.
// Prints fillings with kernel dimension >= 1: dim, tip flag, pairs, integer kernel basis (reduced, rational mod p guessed small) -> basis is computed in python from pairs.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; const ll P=1000003;
int K,t,M; int role[64],mate[64]; ll nodes,cap,sols,hist[8]; 
ll inv(ll a){ll r=1,e=P-2;a%=P;if(a<0)a+=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
void leaf(){sols++; int id[64]={0},g=0;int X[32],Y[32],D[32];for(int s=t+1;s<=t+M;s++)if(role[s]==1){X[g]=s;Y[g]=mate[s];D[g]=abs(s-mate[s]);id[s]=g;id[mate[s]]=g;g++;}
 // cells: slot cell i=1..M is slot t+i ; length cell L=1..M : x if role[L]==1 (L>t) else d
 int ln[64];for(int i=0;i<K;i++){ln[X[i]]=i;ln[D[i]]=i;}
 static ll A[80][34];int R=0,C=K+1;memset(A,0,sizeof A);
 // doubled centre of slot s: 2t + 2*sum_{before} + own ; of length L: 2*sum before+own
 auto sl=[&](int s,ll*r,ll m){r[K]+=2*m;for(int u=t+1;u<s;u++)r[id[u]]+=2*m;r[id[s]]+=m;};
 auto le=[&](int L,ll*r,ll m){for(int u=1;u<L;u++)r[ln[u]]+=2*m;r[ln[L]]+=m;};
 for(int i=0;i<K;i++){sl(X[i],A[R],1);le(X[i],A[R],-1);R++;int s=X[i]>Y[i]?1:-1;sl(X[i],A[R],s);sl(Y[i],A[R],-s);le(D[i],A[R],-1);R++;}
 for(int i=0;i<R;i++)for(int j=0;j<C;j++)A[i][j]=((A[i][j]%P)+P)%P;
 int rk=0;for(int c=0;c<C&&rk<R;c++){int p=-1;for(int i=rk;i<R;i++)if(A[i][c]){p=i;break;}if(p<0)continue;if(p!=rk)for(int j=0;j<C;j++)swap(A[p][j],A[rk][j]);ll v=inv(A[rk][c]);for(int i=rk+1;i<R;i++)if(A[i][c]){ll f=A[i][c]*v%P;for(int j=c;j<C;j++)A[i][j]=(A[i][j]+(P-f)*A[rk][j])%P;}rk++;}
 int dim=C-rk;hist[dim]++;if(dim>=1){printf("%d %d %d",dim,K,t);for(int i=0;i<K;i++)printf(" %d,%d",X[i],Y[i]);puts("");}}
int nx;
void rec(int L){if(++nodes>cap||nx>K||nx+L<K)return;if(L==0){leaf();return;}
 int old=L>t?role[L]:0;
 if(L>t&&role[L]!=2){role[L]=1;nx++;rec(L-1);nx--;role[L]=old;}
 if(L<=t||role[L]!=1){if(L>t)role[L]=2;
  for(int i=t+1;i+L<=t+M;i++){int j=i+L;if(mate[i]||mate[j])continue;for(int w=0;w<2;w++){int x=w?j:i,y=w?i:j;if(x>M||role[x]==2||role[y]==1)continue;int rx=role[x],ry=role[y];role[x]=1;role[y]=2;mate[x]=y;mate[y]=x;rec(L-1);mate[x]=mate[y]=0;role[x]=rx;role[y]=ry;}}
  if(L>t)role[L]=old;}}
int main(int a,char**v){K=atoi(v[1]);t=atoi(v[2]);cap=atoll(v[3]);M=2*K;for(int s=M+1;s<=t+M;s++)role[s]=2;rec(M);
 fprintf(stderr,"K=%d t=%d fillings %lld%s dims:",K,t,sols,nodes>cap?"+":"");for(int i=0;i<8;i++)fprintf(stderr," %lld",hist[i]);fprintf(stderr,"\n");}
