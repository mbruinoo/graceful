// stagesA M : EVERY closed build with up to M brackets, straight from the definition (labels 0..m, node 0 first).
// At every stage with r>=1: separated <=> all steps so far were on x or y; hole out => graceful line iff ... ;
// two-stack index formula; hanging the whole hole on x or on y is graceful (transfer remark).
// At the end: the last node comes off alone (delete, close slot, all lengths different) <=> all steps on x,y; then all come off.
#include <bits/stdc++.h>
using namespace std; int m; int par[32]; vector<array<int,2>> E; long long full=0,good=0,stages=0,tab[2][2];
#define CHECK(c) do{ if(!(c)){ printf("FAILED line %d m=%d:",__LINE__,m); for(auto&e:E)printf(" %d>%d",e[0],e[1]); puts(""); exit(1);} }while(0)
bool graceful(vector<array<int,2>> F){ unsigned s=0; for(auto&e:F){int l=abs(e[0]-e[1]); if(!l||(s>>l&1))return 0; s|=1u<<l;} return s==((1u<<(F.size()+1))-2); }
vector<array<int,2>> closeUp(vector<array<int,2>> F,int s){ for(auto&e:F)for(int&z:e) if(z>s) z--; return F; }
void rec(int p,int P,int q,int Q,bool xy){
  int r=P-p+1; stages++;
  if(r==0){ full++; auto F=E; int w=F.back()[1]; F.pop_back(); bool off=F.empty()||graceful(closeUp(F,w)); CHECK(off==xy); good+=xy;
    if(xy){ auto G=E; while(G.size()>1){ int w=G.back()[1]; G.pop_back(); G=closeUp(G,w); CHECK(graceful(G)); } } return; }
  bool sep=true; for(auto&e:E){ int a=min(e[0],e[1]),b=max(e[0],e[1]); bool over=a<p&&b>P; if(over!=(b-a>Q)) sep=false; }
  CHECK(sep==xy);
  if(sep){ auto F=E; for(auto&e:F)for(int&z:e) if(z>P) z-=r; CHECK(graceful(F)); int x=p-q,y=P+q; CHECK(x+y==p+P); CHECK(x>=0||y<=m);
    for(int c: {x,y}) if(c>=0&&c<=m){ auto G=E; for(int z=p;z<=P;z++)G.push_back({c,z}); CHECK(graceful(G)); } }
  set<array<int,2>> done;
  for(int s:{p,P}) for(int l:{q,Q}) for(int d:{-1,1}){ int u=s+d*l; if(u<0||u>m||(u>=p&&u<=P))continue; if(!done.insert({s,u}).second)continue;
    bool on=(u==p-q||u==P+q); if(r>=2) tab[on][ (u<s)!=(s==p) ? 1:0 ]++; // crossing the hole?
    if(r>=2){ bool cross=(s==p)? u>P : u<p; bool fine=(cross==(l==Q)); CHECK(fine==on); } else CHECK(on);
    E.push_back({u,s}); rec(s==p?p+1:p, s==p?P:P-1, l==q?q+1:q, l==q?Q:Q-1, xy&&on); E.pop_back(); }
}
int main(int c,char**v){ int M=atoi(v[1]); for(m=1;m<=M;m++){ full=good=stages=0; rec(1,m,1,m,true); printf("m=%d closed builds %lld, all on x,y %lld, stages %lld: ok\n",m,full,good,stages); fflush(stdout);} }
