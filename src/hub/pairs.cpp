// pairs: like slots, but (slot of x, depth of y). for a spine word (one rooted bush per spine node) list the slots x (first spine node) can have in a THROAT line
// (all brackets over one gap; the sides are then the two colour classes). Exact. usage: slots "bush list" maxn  -> every word
#include <bits/stdc++.h>
using namespace std;
struct S{int n,l; vector<vector<int>> ad; vector<int> col,at,pos; vector<char> used; int x; unsigned found; int y; vector<unsigned> P; long long cnt,lim; bool over;
 bool place(int u,int s,vector<int>&un){ // returns ok
  at[s]=u;pos[u]=s; for(int w:ad[u]) if(pos[w]>=0){int L=abs(pos[w]-s); if(used[L]) {return false;} used[L]=1; un.push_back(L);} return true;}
 void unplace(int u,vector<int>&un){at[pos[u]]=-1;pos[u]=-1;for(int L:un)used[L]=0;un.clear();}
 int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){ if(over)return; if(++cnt>lim){over=true;return;}
  if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return;
  while(L>0&&used[L])L--;
  if(L==0){ // all lengths done => all nodes placed
   P[pos[x]]|=1u<<dep(pos[y]); return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L; int p=at[a],q=at[b];
   if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a; for(int w:ad[r])if(pos[w]<0){vector<int>un; if(place(w,s,un))rec(L-1); unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2; if(place(u,a,un)){ if(place(w,b,u2))rec(L-1); unplace(w,u2);} unplace(u,un);}
  }}
 unsigned run(int l_){l=l_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);found=0;cnt=0;over=false;rec(n-1);return found;}
};
static void bush(const string&s,int&i,int par,S&t){ // s[i]=='('
 int me=t.n++; t.ad.emplace_back(); t.col.push_back(par<0?0:1-t.col[par]); if(par>=0){t.ad[me].push_back(par);t.ad[par].push_back(me);} i++; while(s[i]=='(')bush(s,i,me,t); i++;}
S build(const vector<string>&w){S t;t.n=0;int prev=-1;for(auto&b:w){int i=0;int me=t.n;bush(b,i,prev,t);prev=me;}t.x=0;return t;}
int main(int c,char**v){ // pairs word-as-indices bushes...   prints for each slot of x the depths y (last spine node) can have
 string W=v[1];vector<string>ww;int last=0;for(char ch:W)ww.push_back(v[2+ch-'0']);S t=build(ww);int n=0;for(size_t i=0;i+1<ww.size();i++)n+=ww[i].size()/2;t.y=n;
 int l=0;for(int k:t.col)l+=k==0;t.P.assign(l,0);t.lim=3000000000LL;t.run(l);printf("%s n=%d l=%d h=%d y %s side%s\n",W.c_str(),t.n,l,t.n-l,t.col[t.y]?"other":"same",t.over?" OVER":"");
 for(int i=0;i<l;i++){printf("  slot %2d: ",i);for(int d=0;d<max(l,t.n-l);d++)putchar(t.P[i]>>d&1?'#':'.');puts("");}}
