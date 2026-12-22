// shells.cpp : one filling of two bare legs (a nodes, b nodes) behind v with t slots, by at most kmax nested shells (WRITEUP.md section 2).
// Shell j (outermost first) has s_j nodes, a left block and a right block; it is a piece of one leg, a bare path with a throat,
// entered from outside at slot i of its start side; the innermost shell, if it ends its leg, is any graceful path.
// The joining arcs use the lengths n_0 = M, n_1, ..., n_{k-1} (n_j = nodes still open before shell j) in any order.
// extern "C" int shell_find(M, a, t, kmax, out): returns k or 0; out = k, then per shell: size, side, leg, entry slot, arc index, direction; then the visiting order.
#include <cstring>
#include <algorithm>
using namespace std;
namespace { int M,K,A,t,sz[8],sd[8],lo[8],hi[8],lb[8],rb[8],n[9],leg[8],ent[8],arc[8],dirn[8],ordr[8],no; bool usedL[8],vis[8],found;
bool okslot(int s,int i){int f=(s+1)/2; if(s>1&&s%2==1&&2*i==f-1)return false; return i>=0&&i<f;}
void rec(int l,int pos,bool fresh){ if(found)return;
  bool rem=false;for(int j=0;j<K;j++)if(leg[j]==l&&!vis[j])rem=true;
  if(!rem){ if(l==0){rec(1,-t,true);return;} found=true;return;}
  for(int j=0;j<K&&!found;j++)if(leg[j]==l&&!vis[j])for(int e=0;e<K&&!found;e++)if(!usedL[e])for(int d=1;d>=(fresh?1:-1)&&!found;d-=2){
    int p=pos+d*n[e];if(p<lo[j]||p>hi[j])continue;int i,q=0;
    bool last=true;for(int x=0;x<K;x++)if(x!=j&&leg[x]==l&&!vis[x])last=false;
    if(j==K-1&&last){ if(sd[j])continue; i=p-lo[j]; }
    else { if(sd[j]==0){if(p>=lo[j]+lb[j])continue;i=p-lo[j];}else{if(p<=hi[j]-rb[j])continue;i=hi[j]-p;}
      if(!okslot(sz[j],i))continue; int s=sz[j],f=(s+1)/2; if(s%2==0)q=sd[j]==0?hi[j]-(s/2-1-i):lo[j]+(s/2-1-i); else q=sd[j]==0?lo[j]+(f-1-i):hi[j]-(f-1-i);}
    vis[j]=1;usedL[e]=1;ent[j]=i;arc[j]=e;dirn[j]=d;ordr[no++]=j;rec(l,q,false);if(found)return;no--;vis[j]=0;usedL[e]=0;}
}
void sizes(int j,int rest){ if(found)return;
  if(j==K){ if(rest)return;
    for(int m=0;m<(1<<K)&&!found;m++){ if(m&1)continue; int s0=0;for(int x=0;x<K;x++){leg[x]=m>>x&1;if(!leg[x])s0+=sz[x];} if(s0!=A&&s0!=M-A)continue; if(s0==M-A&&2*A!=M){ /* shell 0 is in leg 0 by convention; swap names */ }
      for(int sm=0;sm<(1<<K)&&!found;sm++){ int a=1,b=M,r=M;for(int x=0;x<K;x++){sd[x]=sm>>x&1;n[x]=r;lo[x]=a;hi[x]=b;int f=(sz[x]+1)/2,g=sz[x]/2;lb[x]=sd[x]==0?f:g;rb[x]=sz[x]-lb[x];a+=lb[x];b-=rb[x];r-=sz[x];}
        memset(vis,0,sizeof vis);memset(usedL,0,sizeof usedL);no=0;rec(0,-t,true);}}
    return;}
  for(int s=1;s<=rest-(K-1-j)&&!found;s++){sz[j]=s;sizes(j+1,rest-s);} }
}
extern "C" int shell_find(int M_,int a_,int t_,int kmax,int*out){ M=M_;A=a_;t=t_;found=false;
  for(K=2;K<=kmax&&!found;K++){sizes(0,M);if(found)break;}
  if(!found)return 0; out[0]=K;for(int j=0;j<K;j++){int*o=out+1+6*j;o[0]=sz[j];o[1]=sd[j];o[2]=leg[j];o[3]=ent[j];o[4]=arc[j];o[5]=dirn[j];}
  for(int j=0;j<K;j++)out[1+6*K+j]=ordr[j]; return K;}
