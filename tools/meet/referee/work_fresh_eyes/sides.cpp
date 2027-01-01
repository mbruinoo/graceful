// Referee A: section 3 "two sides told apart". v = node numbered 0; phi0 moves v's side, phi1 the other.
// New node numbers distinct and new lengths distinct in every graceful tree on m nodes.
// sides m s
#include <bits/stdc++.h>
using namespace std;
int m,s,N; vector<int>E,par; long long sol,odd;
static char ne[32][32], le_[512][512];
int f(int x){while(par[x]!=x)x=par[x];return x;}
void tree(){
  vector<int>col(m,-1);col[0]=0;for(int it=0;it<m;it++)for(size_t i=0;i<E.size();i+=2){int a=E[i],b=E[i+1];
    if(col[a]>=0&&col[b]<0)col[b]=1-col[a];if(col[b]>=0&&col[a]<0)col[a]=1-col[b];}
  for(int x=0;x<m;x++)for(int y=0;y<m;y++)if(x!=y)ne[2*x+col[x]][2*y+col[y]]=1;
  vector<int>ed;for(size_t i=0;i<E.size();i+=2){int u=2*E[i]+col[E[i]],w=2*E[i+1]+col[E[i+1]];if(u>w)swap(u,w);ed.push_back(u*2*m+w);}
  for(int a:ed)for(int b:ed)if(a!=b)le_[a][b]=1;
}
void rec0(int l){if(!l){tree();return;}for(int a=0;a+l<m;a++){int x=f(a),y=f(a+l);if(x!=y){par[x]=y;E.push_back(a);E.push_back(a+l);rec0(l-1);E.resize(E.size()-2);par[x]=x;}}}
vector<int>vars,phi; vector<vector<array<int,2>>>chk; vector<pair<int,int>>edges; vector<char>present;
bool ok(int k){ // constraints completed by variable vars[k]
  int v=vars[k];
  for(int i=0;i<k;i++)if(ne[v][vars[i]]&&phi[v]==phi[vars[i]])return false;
  for(auto&c:chk[k]){auto[a,b]=edges[c[0]];auto[x,y]=edges[c[1]];if(abs(phi[a]-phi[b])==abs(phi[x]-phi[y]))return false;}
  return true;
}
void rec(int k){
  if(sol>2000000)return;
  if(k==(int)vars.size()){sol++;
    bool good=false;for(int sg:{1,-1}){int c=phi[vars[0]]-sg*(vars[0]/2);bool a=true;for(int v:vars)a&=phi[v]==c+sg*(v/2);good|=a;}
    if(!good)odd++;return;}
  for(int t=0;t<N&&!odd;t++){phi[vars[k]]=t;if(ok(k))rec(k+1);}
}
int main(int c,char**v){m=atoi(v[1]);s=atoi(v[2]);N=m+s;par.resize(m);iota(par.begin(),par.end(),0);rec0(m-1);
  vector<int>pos(2*m,-1);for(int x=0;x<2*m;x++){bool u=false;for(int y=0;y<2*m;y++)u|=ne[x][y];if(u){pos[x]=vars.size();vars.push_back(x);}}
  int M=2*m; vector<int>codes;for(int a=0;a<M*M;a++){bool u=false;for(int b=0;b<M*M;b++)u|=le_[a][b];if(u)codes.push_back(a);}
  for(int a:codes)edges.push_back({a/M,a%M});
  chk.resize(vars.size());
  for(size_t i=0;i<codes.size();i++)for(size_t j=i+1;j<codes.size();j++)if(le_[codes[i]][codes[j]]){
    int last=max({pos[edges[i].first],pos[edges[i].second],pos[edges[j].first],pos[edges[j].second]});chk[last].push_back({(int)i,(int)j});}
  phi.assign(2*m,-1);rec(0);
  printf("m=%d s=%d variables=%zu %s\n",m,s,vars.size(),odd?"other rules exist":"only shifts and mirrors");fflush(stdout);
}
