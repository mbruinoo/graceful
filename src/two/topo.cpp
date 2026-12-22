// topo.cpp : shell.cpp with every pattern written out, with the (a, t) it fills (a*1000+t), for cover.py, check_isl.py and check_par.py.   topo M K > out/tK_M
// shell.cpp : fillings by k nested shells with permuted joining arcs.   shell M k [show]
// Slots 1..M, v at -t.  Shell j (outermost first): s_j slots, left block and right block; the start's side is the larger one when s_j is odd.
// A bare piece entered on slot i (from outside, on its start's side) leaves at depth i (from the throat): even size: other side, odd size: same side.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std; int M,K; 
int sz[8],sd[8],lo[8],hi[8],lb[8],rb[8],n[9]; // interval lo..hi of shell j before it is taken out, lb left block, rb right block
int leg[8]; bool usedL[8],vis[8]; int ent[8],arc[8],dirn[8]; vector<int> ordr;
struct Sol{int k;int s[8],sd[8],leg[8],ent[8],arc[8],dir[8],ord[8];};
#include <map>
#include <string>
map<string,vector<int>> topo;
bool got[400][400];int cnt_[400][400]; Sol sol[400][400]; int t; int curA; 
bool okslot(int s,int i,bool inner){int f=(s+1)/2; if(s>1&&s%2==1&&2*i==f-1&&!inner)return false; return i>=0&&i<f;}
void rec(int l,int pos,bool fresh,int left){ // extend leg l from position pos
  bool rem=false;for(int j=0;j<K;j++)if(leg[j]==l&&!vis[j])rem=true;
  if(!rem){ if(l==0){rec(1,-t,true,left);return;} int a=curA; {string z=to_string(K)+":";for(int j=0;j<K;j++)z+=char('0'+sd[j]);z+=":";int m=0;for(int j=0;j<K;j++)z+=char('0'+leg[j]);z+=":";for(int x:ordr)z+=char('0'+x);z+=":";for(int x:ordr)z+=char('0'+arc[x]);z+=":";for(int x:ordr)z+=dirn[x]>0?'+':'-';auto&V=topo[z];int c=a*1000+t;if(V.empty()||V.back()!=c)V.push_back(c);} if(!got[a][t]){got[a][t]=1;Sol&S=sol[a][t];S.k=K;for(int j=0;j<K;j++){S.s[j]=sz[j];S.sd[j]=sd[j];S.leg[j]=leg[j];S.ent[j]=ent[j];S.arc[j]=arc[j];S.dir[j]=dirn[j];S.ord[j]=ordr[j];}}cnt_[a][t]++;return;}
  for(int j=0;j<K;j++)if(leg[j]==l&&!vis[j])for(int e=0;e<K;e++)if(!usedL[e])for(int d=1;d>=(fresh?1:-1);d-=2){
    int p=pos+d*n[e];if(p<lo[j]||p>hi[j])continue;int i;
    bool last=true;for(int x=0;x<K;x++)if(x!=j&&leg[x]==l&&!vis[x])last=false;
    int q;
    if(j==K-1&&last){ i=p-lo[j]; q=0; if(sd[j])continue; } // innermost and last of its leg: any graceful path
    else { if(sd[j]==0){if(p>=lo[j]+lb[j])continue;i=p-lo[j];}else{if(p<=hi[j]-rb[j])continue;i=hi[j]-p;}
      if(!okslot(sz[j],i,false))continue; int s=sz[j],f=(s+1)/2; if(s%2==0){q=sd[j]==0?hi[j]-(s/2-1-i):lo[j]+(s/2-1-i);}else q=sd[j]==0?lo[j]+(f-1-i):hi[j]-(f-1-i);}
    vis[j]=1;usedL[e]=1;ent[j]=i;arc[j]=e;dirn[j]=d;ordr.push_back(j);rec(l,q,false,left-1);ordr.pop_back();vis[j]=0;usedL[e]=0;}
}
void sizes(int j,int rest){ if(j==K){if(rest)return; for(int m=1;m<(1<<K)-1;m++){curA=0;for(int x=0;x<K;x++){leg[x]=m>>x&1;if(!leg[x])curA+=sz[x];}
      // symmetric labels: keep leg 0 = the leg of shell 0
      if(leg[0])continue;
      for(int sm=0;sm<(1<<K);sm++){ int a=1,b=M,r=M;for(int x=0;x<K;x++){sd[x]=sm>>x&1;n[x]=r;lo[x]=a;hi[x]=b;int f=(sz[x]+1)/2,g=sz[x]/2;lb[x]=sd[x]==0?f:g;rb[x]=sz[x]-lb[x];a+=lb[x];b-=rb[x];r-=sz[x];}
        for(t=0;t<=M-2;t++)rec(0,-t,true,K);}}return;}
  for(int s=1;s<=rest-(K-1-j);s++){sz[j]=s;sizes(j+1,rest-s);} }
int main(int c,char**v){M=atoi(v[1]);int k1=atoi(v[2]);for(K=2;K<=k1;K++)sizes(0,M);
 for(auto&p:topo){sort(p.second.begin(),p.second.end());p.second.erase(unique(p.second.begin(),p.second.end()),p.second.end());printf("%s",p.first.c_str());for(int x:p.second)printf(" %d",x);puts("");}}
