// own search over stackings (at most 3 pieces per leg) for one triple; prints k, order, cut->boundary, piece lengths
#include <bits/stdc++.h>
using namespace std;
int L[3],k[3],len[3][3],st[3][3],B,off[10][2],Mm[10],posn[3][3],ans[3][3],H;
bool dfs(int j,int i,int upP,int ucol,unsigned usedm){
  if(j==3) return true;
  int q=posn[j][i], s=st[j][i]&1, m=len[j][i];
  for(int b=0;b<B;b++){ if(usedm>>b&1) continue;
    int x=Mm[b]-1-upP-off[q][s];
    if(x<0||x>(m-1)/2) continue; if((m&1)&&x>=1&&m==4*x+1) continue;
    ans[j][i]=b;
    if(i+1<k[j]){ int fc=(s+m-1)&1; int up=off[q][fc]+(m-1)/2-x; if(dfs(j,i+1,up,fc,usedm|1u<<b)) return true; }
    else if(dfs(j+1,0,H,0,usedm|1u<<b)) return true; }
  return false; }
bool orders(){ B=k[0]+k[1]+k[2]; vector<pair<int,int>> bl; for(int j=0;j<3;j++) for(int i=0;i<k[j];i++) bl.push_back({j,i});
  vector<int> p(B); iota(p.begin(),p.end(),0);
  do{ int low[2]={0,0},tot=0; for(int q=0;q<B;q++){ auto [j,i]=bl[p[q]]; posn[j][i]=q; off[q][0]=low[0]; off[q][1]=low[1]; int s=st[j][i]&1,m=len[j][i]; low[s]+=(m+1)/2; low[1-s]+=m/2; tot+=m; Mm[q]=tot; }
      H=low[0]; if(dfs(0,0,H,0,0)){ printf("%d %d %d\n",k[0],k[1],k[2]); for(int q=0;q<B;q++) printf("%d %d ",bl[p[q]].first,bl[p[q]].second); printf("\n"); for(int j=0;j<3;j++) for(int i=0;i<k[j];i++) printf("%d ",ans[j][i]); printf("\n"); for(int j=0;j<3;j++) for(int i=0;i<k[j];i++) printf("%d ",len[j][i]); printf("\n"); return true; }
  }while(next_permutation(p.begin(),p.end())); return false; }
bool cuts(int j){ if(j==3) return orders();
  int a=L[j];
  if(k[j]==1){ st[j][0]=1; len[j][0]=a; return cuts(j+1); }
  for(int x=1;x<a;x++){ st[j][0]=1; len[j][0]=x; st[j][1]=x+1; 
    if(k[j]==2){ len[j][1]=a-x; if(cuts(j+1)) return true; }
    else for(int y=1;x+y<a;y++){ len[j][1]=y; st[j][2]=x+y+1; len[j][2]=a-x-y; if(cuts(j+1)) return true; } }
  return false; }
int main(int c,char**v){ for(int j=0;j<3;j++) L[j]=atoi(v[j+1]);
  for(int tot=3;tot<=9;tot++) for(k[0]=1;k[0]<=3;k[0]++) for(k[1]=1;k[1]<=3;k[1]++){ k[2]=tot-k[0]-k[1]; if(k[2]<1||k[2]>3) continue; if(cuts(0)) return 0; }
  printf("NONE\n"); }
