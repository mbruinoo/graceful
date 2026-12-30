// server: read "n npin / col.. / edges / pins(node place)", print places or FAIL
#include <bits/stdc++.h>
using namespace std;
int n;vector<int>col,pl;vector<pair<int,int>>E;vector<int>at[2];long left_;mt19937 R(7);vector<char>used;int sz[2];
bool put(int v,int x,vector<int>&un,vector<vector<int>>&adj){int c=col[v];if(x<0||x>=sz[c]||at[c][x]>=0||pl[v]>=0)return false;pl[v]=x;at[c][x]=v;un.push_back(~v);for(int u:adj[v])if(pl[u]>=0){int q=x+pl[u];if(q>n-2||used[q])return false;used[q]=1;un.push_back(q);}return true;}
void undo(vector<int>&un){for(int k=un.size()-1;k>=0;k--){int e=un[k];if(e>=0)used[e]=0;else{int v=~e;at[col[v]][pl[v]]=-1;pl[v]=-1;}}un.clear();}
vector<vector<int>>adj;
bool fits(int v,int x){int c=col[v];if(x<0||x>=sz[c]||at[c][x]>=0)return false;int seen[8],k=0;for(int u:adj[v])if(pl[u]>=0){int q=x+pl[u];if(q>n-2||used[q])return false;for(int i=0;i<k;i++)if(seen[i]==q)return false;if(k<8)seen[k++]=q;}return true;}
bool moves(int s,vector<array<int,4>>&o,size_t cut){o.clear();int lo=max(0,s-sz[1]+1),hi=min(sz[0]-1,s);
 for(int x=lo;x<=hi;x++){int y=s-x,p=at[0][x],q=at[1][y];if(p>=0&&q>=0)continue;
  if(p>=0){for(int v:adj[p])if(pl[v]<0&&fits(v,y))o.push_back({v,y,-1,0});}
  else if(q>=0){for(int v:adj[q])if(pl[v]<0&&fits(v,x))o.push_back({v,x,-1,0});}
  else for(int w=0;w<n;w++)if(!col[w]&&pl[w]<0&&fits(w,x))for(int v:adj[w])if(pl[v]<0&&fits(v,y))o.push_back({w,x,v,y});
  if(o.size()>cut)return 1;}return 1;}
int left2;
int rec(){if(!left2)return 1;if(--left_<0)return -1;int h=n-2;while(used[h])h--;int l=0;while(used[l])l++;
 vector<array<int,4>>A,B;moves(h,A,1000);if(A.empty())return 0;if(l!=h){moves(l,B,A.size());if(B.empty())return 0;if(B.size()<A.size())A.swap(B);}
 shuffle(A.begin(),A.end(),R);vector<int>un;for(auto&c:A){int save=left2;bool g=put(c[0],c[1],un,adj)&&(c[2]<0||put(c[2],c[3],un,adj));
  if(g){int k=0;for(int e:un)if(e>=0)k++;left2-=k;int z=rec();if(z)return z;left2=save;}undo(un);}return 0;}
int main(){int np;while(cin>>n>>np){col.assign(n,0);sz[0]=sz[1]=0;for(int&c:col){cin>>c;sz[c]++;}E.assign(n-1,{});adj.assign(n,{});for(auto&e:E){cin>>e.first>>e.second;adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
 vector<pair<int,int>>P(np);for(auto&p:P)cin>>p.first>>p.second;int ok=0;
 for(int t=0;t<3000&&!ok;t++){pl.assign(n,-1);at[0].assign(sz[0],-1);at[1].assign(sz[1],-1);used.assign(n,0);left_=3000+30L*n+20L*t;vector<int>un;bool g=1;for(auto&p:P)g=g&&put(p.first,p.second,un,adj);if(!g)break;left2=n-1;for(int e:un)if(e>=0)left2--;int z=rec();if(z==1){ok=1;for(int x:pl)if(x<0)ok=0;}else if(z==0)break;}
 if(!ok)printf("FAIL\n");else{for(int x:pl)printf("%d ",x);printf("\n");}fflush(stdout);}}
