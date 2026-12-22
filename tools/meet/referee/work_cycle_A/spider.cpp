// Exact search for C_k lines of SPIDERS, v = the centre on slot 0 (own code, referee cycle_A).
// A path with v inside is the spider with two legs; a broom is a spider with many legs of length 1.
// usage: spider k secs mode leg1 leg2 ...     mode 0: find one, 1: count all
// State: for every slot c its parent p(c)=c+-pi(c).  Rule: every slot >=1 has at most one child, slot 0 has exactly #legs.
// Branch on the tightest of: a slot without parent, a length without owner.  Prune: chains of pi of more than k slots;
// a closed ring of p; leg lengths that finish wrong.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <vector>
#include <map>
#include <algorithm>
using namespace std; typedef long long ll;
int N,K,R; int par[130],pi_[130],inv_[130],kid[130]; // kid[x]: child of x (x>=1) or 0
int need[130],root; ll nodes=0,found=0; double secs; clock_t t0; bool out=false; int mode; int sol[130];
int top[130],bot[130],len[130]; // path pieces: for piece ends: other end + size; we recompute by walking (short enough)
int chainLen(int c){ // number of slots on the pi-chain through c (open), or 0 if closed
  int n=1,x=c; while(pi_[x]){x=pi_[x]; if(x==c)return 0; n++;} x=c; while(inv_[x]){x=inv_[x];n++;} return n;}
bool put(int c,int d,int p,int&undo){ // assume c free, d free
  if(p<0||p>N||p==c)return false; if(p&&kid[p])return false; if(!p&&root==R)return false;
  // chain: joining tail c (end of a chain) to head d
  int a=1,x=c; while(inv_[x]){x=inv_[x];a++;} if(x==d){ if(a>K)return false; } else { int b=1,y=d; while(pi_[y]){y=pi_[y];b++;} if(a+b>K)return false; }
  // tree pieces: from p go up; must not reach c
  int s=1; x=p; while(x&&par[x]>=0){x=par[x];s++;} // x root of piece (0 or parentless)
  if(x==c)return false;
  int dn=1; int y=c; while(kid[y]){y=kid[y];dn++;}
  // if piece hangs on 0: length so far; must fit a leg still needed
  par[c]=p; pi_[c]=d; inv_[d]=c; if(p)kid[p]=c; else root++;
  undo=p; 
  if(p==0||x==0){ int L=dn+(p?s-1:0); /* slots on this leg so far */ 
     // the leg is finished only if its last slot cannot get a child any more; here only the upper bound is used
     bool ok=false; for(int i=N;i>=L;i--)if(need[i]){ok=true;break;} if(!ok){ if(p)kid[p]=0; else root--; par[c]=-1;pi_[c]=0;inv_[d]=0; return false;} }
  else { int L=dn+s; if(L>N) {} bool ok=false; for(int i=N;i>=dn+s-1+0;i--)if(need[i]){ok=true;break;} if(!ok){ if(p)kid[p]=0; else root--; par[c]=-1;pi_[c]=0;inv_[d]=0; return false;} }
  return true; }
void take(int c,int d,int p){ if(p)kid[p]=0; else root--; par[c]=-1;pi_[c]=0;inv_[d]=0; }
bool finish(){ vector<int> l; for(int c=1;c<=N;c++)if(par[c]==0){int n=1,y=c;while(kid[y]){y=kid[y];n++;}l.push_back(n);} 
  int cnt[130]={0}; for(int x:l)cnt[x]++; for(int i=1;i<=N;i++)if(cnt[i]!=need[i])return false; return true; }
bool okp(int c,int p){ return p>=0&&p<=N&&p!=c&&(p?!kid[p]:root<R); }
void rec(int left){ if(out)return; if((++nodes&1023)==0&&(double)(clock()-t0)/CLOCKS_PER_SEC>secs){out=true;return;}
  if(!left){ if(finish()){ if(!found)memcpy(sol,par,sizeof par); found++; if(!mode)out=true; } return; }
  int best=1<<30,bt=0,bi=0;
  static int cl[130],hl[130];
  int Cl[130],Hl[130]; for(int c=1;c<=N;c++){Cl[c]=Hl[c]=0;}
  // chain position: up-length at tails (free pi), down-length at heads (free inv)
  int headOf[130];
  for(int c=1;c<=N;c++)if(!pi_[c]){int a=1,x=c;while(inv_[x]){x=inv_[x];a++;}Cl[c]=a;headOf[c]=x;}
  for(int d=1;d<=N;d++)if(!inv_[d]){int b=1,x=d;while(pi_[x]){x=pi_[x];b++;}Hl[d]=b;}
  auto good=[&](int c,int d){return headOf[c]==d||Cl[c]+Hl[d]<=K;};
  for(int c=N;c>=1&&best>1;c--)if(!pi_[c]){int n=0;for(int d=1;d<=N&&n<best;d++)if(!inv_[d]&&good(c,d))n+=okp(c,c-d)+okp(c,c+d);if(n<best){best=n;bt=0;bi=c;}}
  for(int d=N;d>=1&&best>1;d--)if(!inv_[d]){int n=0;for(int c=1;c<=N&&n<best;c++)if(!pi_[c]&&good(c,d))n+=okp(c,c-d)+okp(c,c+d);if(n<best){best=n;bt=1;bi=d;}}
  // slots that still want a child: all but the R leaves
  int un=0; for(int x=1;x<=N;x++)if(!kid[x]){ bool can=false; for(int c=1;c<=N&&!can;c++)if(!pi_[c]&&c!=x){int d=abs(c-x); if(!inv_[d]&&good(c,d))can=true;} if(!can)un++; }
  if(un>R)return;
  if(best==0)return;
  for(int o=1;o<=N;o++){ int c=bt?o:bi,d=bt?bi:o; if(pi_[c]||inv_[d]||!good(c,d))continue;
    for(int s=0;s<2;s++){int p=s?c+d:c-d; if(!okp(c,p))continue; int u; if(put(c,d,p,u)){rec(left-1);take(c,d,p);} if(out)return;} } }
int main(int a,char**v){ K=atoi(v[1]);secs=atof(v[2]);mode=atoi(v[3]);R=a-4;N=0;for(int i=4;i<a;i++){int l=atoi(v[i]);need[l]++;N+=l;} memset(par,-1,sizeof par);
  t0=clock(); rec(N); printf("k=%d n=%d legs",K,N+1); if(R<=4)for(int i=4;i<a;i++)printf(" %s",v[i]); else printf(" %s and %d more, last %s",v[4],R-2,v[a-1]);
  bool to=out&&!(found&&!mode); printf(" : %s %lld  nodes=%lld %.1fs",found?"YES":to?"TIMEOUT":"NONE",found,nodes,(double)(clock()-t0)/CLOCKS_PER_SEC); if(to&&found)printf(" (count cut off)");
  if(found){ // re-check from the definition
    bool ok=true; int s[130]={0},mx=0; for(int c=1;c<=N;c++){int d=abs(c-sol[c]);ok&=!s[d];s[d]=1;int x=c,n=0;while(x){x=sol[x];if(++n>N){ok=false;break;}}}
    for(int c=1;c<=N;c++){int x=c,n=0;do{x=abs(x-sol[x]);n++;}while(x!=c);mx=max(mx,n);} printf(" check=%s longest=%d parents",ok?"ok":"BAD",mx); if(!mode)for(int c=1;c<=N;c++)printf(" %d",sol[c]); }
  printf("\n"); }
