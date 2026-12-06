/* Referee brute force. Input lines: n v e1a e1b ... (vertices 0..n-1, n-1 edges).
   Output per line: G A  where G=1 iff a graceful labeling (labels 1..n) gives v label 1,
   A=1 iff a growth labeling gives v label 1 (v is an anchor). Leaf-symmetry pruning only. */
#include <stdio.h>
#include <string.h>
#define MX 64
int n, v, ea[MX], eb[MX], deg[MX], adj[MX][MX], lab[MX], usedL[MX+1], usedD[MX+1];
int isleaf(int x){return deg[x]==1;}
/* for leaf x with parent p: allowed only if no lower-index unlabelled leaf of p */
int leafok(int x){ if(!isleaf(x)) return 1; int p=adj[x][0];
  for(int i=0;i<deg[p];i++){int y=adj[p][i]; if(y<x && isleaf(y) && !lab[y]) return 0;} return 1;}

int setlab(int x,int L){ /* returns 1 if consistent; pushes changes */
  if(usedL[L]) return 0;
  for(int i=0;i<deg[x];i++){int y=adj[x][i]; if(lab[y]){int d=L>lab[y]?L-lab[y]:lab[y]-L; if(usedD[d]) return 0;}}
  /* check no duplicate among new diffs */
  int ds[MX],nd=0;
  for(int i=0;i<deg[x];i++){int y=adj[x][i]; if(lab[y]){int d=L>lab[y]?L-lab[y]:lab[y]-L; for(int j=0;j<nd;j++) if(ds[j]==d) return 0; ds[nd++]=d;}}
  lab[x]=L; usedL[L]=1; for(int j=0;j<nd;j++) usedD[ds[j]]=1;
  return 1;}
void unset(int x){ for(int i=0;i<deg[x];i++){int y=adj[x][i]; if(lab[y]){int d=lab[x]>lab[y]?lab[x]-lab[y]:lab[y]-lab[x]; usedD[d]=0;}}
  usedL[lab[x]]=0; lab[x]=0;}
int grace(int k){
  while(k>=1 && usedD[k]) k--;
  if(k==0) return 1;
  for(int e=0;e<n-1;e++){int x=ea[e],y=eb[e]; if(lab[x]&&lab[y]) continue;
    for(int o=0;o<2;o++){int p=o?y:x,q=o?x:y; /* p gets a, q gets a+k */
      if(lab[p]&&lab[q]) continue;
      if(lab[p]){int b=lab[p]+k; if(b>n||!leafok(q)) continue; if(setlab(q,b)){ if(grace(k-1)) return 1; unset(q);} }
      else if(lab[q]){int a=lab[q]-k; if(a<1||!leafok(p)) continue; if(setlab(p,a)){ if(grace(k-1)) return 1; unset(p);} }
      else { if(!leafok(p)||!leafok(q)) continue;
        for(int a=1;a+k<=n;a++){ if(usedL[a]||usedL[a+k]) continue;
          if(setlab(p,a)){ if(setlab(q,a+k)){ if(grace(k-1)) return 1; unset(q);} unset(p);} } }
    }}
  return 0;}
int grow(int k){
  if(k==0) return 1;
  for(int u=0;u<n;u++) if(lab[u]) for(int i=0;i<deg[u];i++){int c=adj[u][i]; if(lab[c]||!leafok(c)) continue;
     for(int s=-1;s<=1;s+=2){int L=lab[u]+s*k; if(L<1||L>n||usedL[L]) continue;
        /* growth: c's only labelled neighbour is u (tree) so diff=k must be unused */
        if(usedD[k]) continue;
        if(setlab(c,L)){ if(grow(k-1)) return 1; unset(c);} }}
  return 0;}
int main(){
  while(scanf("%d %d",&n,&v)==2){
    memset(deg,0,sizeof deg);
    for(int e=0;e<n-1;e++){scanf("%d %d",&ea[e],&eb[e]); adj[ea[e]][deg[ea[e]]++]=eb[e]; adj[eb[e]][deg[eb[e]]++]=ea[e];}
    int G,A;
    memset(lab,0,sizeof lab);memset(usedL,0,sizeof usedL);memset(usedD,0,sizeof usedD);
    lab[v]=1;usedL[1]=1; G=grace(n-1);
    memset(lab,0,sizeof lab);memset(usedL,0,sizeof usedL);memset(usedD,0,sizeof usedD);
    lab[v]=1;usedL[1]=1; A=grow(n-1);
    printf("%d %d\n",G,A); fflush(stdout);
  }}
