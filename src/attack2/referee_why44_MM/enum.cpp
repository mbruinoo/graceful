// Exhaustive enumerator of all valid deals of spider (L,2,1).
// usage: enum Lmin Lmax   -> prints one line per deal: L a b c p1 ... pL
// centre 0; leaf label a; 2-leg 0->b->c with lengths b, e=|c-b|<b; long leg lengths = rest of 1..m decreasing.
#include <bits/stdc++.h>
using namespace std;
int L,m; bool vis[4000]; int pos[4000]; long long cntdeals;
int a,b,c,e;
static inline int nextlen(int d){ d--; while(d==a||d==b||d==e) d--; return d; }
void dfs(int i,int p,int d){ // step i uses length d
  if(i>L){ printf("%d %d %d %d",L,a,b,c); for(int j=1;j<=L;j++) printf(" %d",pos[j]); printf("\n"); cntdeals++; return;}
  int q=p+d; if(q<=m && !vis[q]){vis[q]=1;pos[i]=q;dfs(i+1,q,i<L?nextlen(d):0);vis[q]=0;}
  q=p-d; if(q>=0 && !vis[q]){vis[q]=1;pos[i]=q;dfs(i+1,q,i<L?nextlen(d):0);vis[q]=0;}
}
int main(int argc,char**argv){
  int Lmin=atoi(argv[1]),Lmax=atoi(argv[2]);
  for(L=Lmin;L<=Lmax;L++){
    m=L+3; cntdeals=0;
    for(a=1;a<=m;a++)for(b=1;b<=m;b++){ if(b==a) continue;
      for(e=1;e<b;e++){ if(e==a) continue;
        for(int sg=0;sg<2;sg++){
          c = sg? b+e : b-e; if(c<1||c>m||c==a||c==b) continue;
          vis[0]=vis[a]=vis[b]=vis[c]=1;
          int d0=m+1; d0=nextlen(d0);
          dfs(1,0,d0);
          vis[0]=vis[a]=vis[b]=vis[c]=0;
        }
      }
    }
    fprintf(stderr,"L=%d deals=%lld\n",L,cntdeals);
  }
}
