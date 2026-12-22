// every inner tree of the box (lam; L, R): slots -L..lam-1+R, outer slots glued into O. Own search from the definitions.
// prints: trees; classes under jumps of all inner brackets; Claim E failures; Claim X failures; where the push stalls.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <queue>
#include <unordered_map>
#include <algorithm>
using namespace std; typedef vector<signed char> S; typedef unsigned long long U;
int lam,L,R,W; vector<S> T; unordered_map<U,int> id;
int nd(int s){ return s<L||s>=L+lam?lam:s-L; }
U key(const S&p){U k=0;for(int g=1;g<=lam;g++)k=k*32+p[g];return k;}
void rec(int k,S&p,vector<int> u){ if(!k){id[key(p)]=T.size();T.push_back(p);return;} for(int q=0;q+k<W;q++){int a=nd(q),b=nd(q+k);int ra=u[a],rb=u[b];if(ra==rb)continue;vector<int>w=u;for(int&x:w)if(x==ra)x=rb;p[k]=q;rec(k-1,p,w);} }
void branch(const S&p,int g,vector<char>&in){ vector<int>u(lam+1);for(int i=0;i<=lam;i++)u[i]=i; for(int k=1;k<=lam;k++)if(k!=g){int a=u[nd(p[k])],b=u[nd(p[k]+k)];for(int&x:u)if(x==a)x=b;} in.resize(lam+1);for(int i=0;i<=lam;i++)in[i]=u[i]!=u[lam]; }
template<class F> void nbr(int i,int gmax,F f){ S p=T[i]; vector<char>in; for(int g=1;g<=gmax;g++){branch(T[i],g,in);int o=p[g];for(int q=0;q+g<W;q++)if(q!=o&&in[nd(q)]!=in[nd(q+g)]){p[g]=q;f(id.at(key(p)));}p[g]=o;} }
void show(int i){ for(int k=lam;k;k--)printf(" %d:%d~%d",k,T[i][k]-L,T[i][k]-L+k); puts(""); }
int comps(int gmax,vector<int>&c){ int n=T.size(),m=0;c.assign(n,-1);for(int i=0;i<n;i++)if(c[i]<0){queue<int>q;q.push(i);c[i]=m;while(!q.empty()){int a=q.front();q.pop();nbr(a,gmax,[&](int b){if(c[b]<0){c[b]=m;q.push(b);}});}m++;}return m;}
int main(int ac,char**av){ lam=atoi(av[1]);L=atoi(av[2]);R=atoi(av[3]);W=L+R+lam; S p(lam+1,0);vector<int>u(lam+1);for(int i=0;i<=lam;i++)u[i]=i;rec(lam,p,u); int n=T.size();
  vector<int>c; int m=comps(lam,c); printf("box (%d;%d,%d) trees %d classes %d",lam,L,R,n,m);
  vector<char>in; vector<int>sm; 
  // Claim E: classes under brackets < lam; lam stays put. A class fails if e>=1 and no member has a slot below e in B (mirror when lam hangs to the left)
  { int k=comps(lam-1,sm); vector<char>ok(k,0); for(int i=0;i<n;i++){ branch(T[i],lam,in); int a=T[i][lam]-L; if(a>=0&&a<lam&&a+lam>=lam){ int e=a; if(!e)ok[sm[i]]=1; for(int s=0;s<e;s++)if(in[s])ok[sm[i]]=1; } if(a<0){ int e=a+lam; if(e==lam-1)ok[sm[i]]=1; for(int s=e+1;s<lam;s++)if(in[s])ok[sm[i]]=1; } }
    printf(" E-fail %d",(int)count(ok.begin(),ok.end(),0)); }
  // Claim X
  { vector<char>ok(m,0); for(int i=0;i<n;i++){ bool l=true,r=true; for(int g=1;g<=lam;g++){ if(T[i][g]==0)l=false; if(T[i][g]+g==W-1)r=false;} if((L&&l)||(R&&r))ok[c[i]]=1; } int f=count(ok.begin(),ok.end(),0); printf(" X-fail %d%s",f,(L+R<2||(L==1&&R==1))?" (excluded box)":""); }
  // push right with the seats that exist: stalls = no push left, goal not reached, not a word
  int st=0,first=-1,both=0,fb=-1; for(int i=0;i<n;i++){ branch(T[i],lam,in); if(in[0]||in[lam-1])continue; bool can=false,word=true; for(int g=1;g<=lam;g++){ branch(T[i],g,in);int t=lam-1;while(!in[t])t--; if(T[i][g]-L!=t){word=false; if(t+g<=lam-1+R)can=true;} } bool cl=false,wl=true; for(int g=1;g<=lam;g++){ branch(T[i],g,in);int t=0;while(!in[t])t++; if(T[i][g]+g-L!=t){wl=false; if(t-g>=-L)cl=true;} }
    if(!can&&!word){ if(!st++)first=i; if(!cl&&!wl&&!both++)fb=i; } }
  printf(" push-stall %d",st); if(first>=0){printf(" e.g.");show(first);} else puts(""); if(both){printf("   stalls both ways %d e.g.",both);show(fb);} }
