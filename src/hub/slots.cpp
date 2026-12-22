// slots: for a spine word (one rooted bush per spine node) list the slots x (first spine node) can have in a THROAT line
// (all brackets over one gap; the sides are then the two colour classes). Exact. usage: slots "bush list" maxn  -> every word
#include <bits/stdc++.h>
using namespace std;
struct S{int n,l; vector<vector<int>> ad; vector<int> col,at,pos; vector<char> used; int x; unsigned found; long long cnt,lim; bool over;
 bool place(int u,int s,vector<int>&un){ // returns ok
  at[s]=u;pos[u]=s; for(int w:ad[u]) if(pos[w]>=0){int L=abs(pos[w]-s); if(used[L]) {return false;} used[L]=1; un.push_back(L);} return true;}
 void unplace(int u,vector<int>&un){at[pos[u]]=-1;pos[u]=-1;for(int L:un)used[L]=0;un.clear();}
 void rec(int L){ if(over)return; if(++cnt>lim){over=true;return;}
  if(pos[x]>=0 && (found>>pos[x]&1)) return;
  while(L>0&&used[L])L--;
  if(L==0){ // all lengths done => all nodes placed
   found|=1u<<pos[x]; return;}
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
#ifndef LIB
int main(int c,char**v){int maxn=atoi(v[1]);vector<string>B(v+2,v+c);vector<int>sz;for(auto&b:B)sz.push_back(b.size()/2);
 vector<vector<int>> words={{}};
 map<string,long>st; 
 for(size_t q=0;q<words.size();q++){auto w=words[q];int n=0;for(int i:w)n+=sz[i];
  if(n){vector<string>ww;for(int i:w)ww.push_back(B[i]);S t=build(ww);int l=0;for(int k:t.col)l+=k==0;t.lim=20000000;unsigned f=t.run(l);
   unsigned full=(1u<<l)-1; if(f!=full||t.over){printf("%d ",n);for(int i:w)printf("%d",i);printf(" l=%d h=%d miss:",l,n-l);for(int i=0;i<l;i++)if(!(f>>i&1))printf(" %d",i);int ev=0;for(int u=0;u<n;u++)ev+=t.ad[u].size()%2==0;printf(" evennodes=%d xeven=%d%s\n",ev,(int)(t.ad[0].size()%2==0),t.over?" OVER":"");}
   st["n"+to_string(n)+(f==full?" full":" miss")]++;}
  for(size_t i=0;i<B.size();i++)if(n+sz[i]<=maxn){auto z=w;z.push_back(i);words.push_back(z);}}
 for(auto&p:st)fprintf(stderr,"%s %ld\n",p.first.c_str(),p.second);}
#endif
