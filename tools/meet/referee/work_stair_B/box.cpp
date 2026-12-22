// Referee B: exact components of the box (lam; L, R): lam inner slots, outer slots -L..-1 and lam..lam-1+R glued to one node O.
//   ./box X lam L R      all inner trees, all brackets 1..lam may jump: number of components (1 = joined => local claim and Claim X hold in this box)
//   ./box E lam L R [e]  lam held on e ~ e+lam (every e with 1 <= e < R unless given): components under jumps of 1..lam-1; a component with no slot below e
//                        in the block of e is a counterexample to Claim E.  Prints how many components there are and how many are dead.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; typedef long long ll; typedef unsigned int ui;
static int lam,L,R,top; static vector<u> key; static vector<ui> uf; static u mul[20]; static int W;
static ui find(ui x){ while(uf[x]!=x){ uf[x]=uf[uf[x]]; x=uf[x]; } return x; }
static vector<ui> idx; static int sh; static void index_(){ u mx=key.back(); sh=0; while((mx>>sh)>=(1u<<24)) sh++; idx.assign((mx>>sh)+2,0); for(u k:key) idx[(k>>sh)+1]++; for(size_t i=1;i<idx.size();i++) idx[i]+=idx[i-1]; }
static ui look(u k){ ui a=idx[k>>sh],b=idx[(k>>sh)+1]; auto it=lower_bound(key.begin()+a,key.begin()+b,k); if(it==key.begin()+b||*it!=k){ puts("lookup failed"); exit(1);} return it-key.begin(); }
// component masks: bit i = slot i, bit lam = O
static inline int bit(int x){ return (x<0||x>=lam)?lam:x; }
static void gen(int g,vector<ui>&c,u k){ if(!g){ key.push_back(k); return; } for(int x=-L;x+g<=lam-1+R;x++){ int a=bit(x),b=bit(x+g); if(a==b||c[a]==c[b]) continue; vector<ui> o=c; ui m=c[a]|c[b]; for(int i=0;i<=lam;i++) if(m>>i&1) o[i]=m; gen(g-1,o,k+mul[g]*(x+L)); } }
static void dec(u k,int*x){ for(int g=top;g>=1;g--){ x[g]=k/mul[g]; k%=mul[g]; x[g]-=L; } }
int main(int ac,char**av){ char m=av[1][0]; lam=atoi(av[2]);L=atoi(av[3]);R=atoi(av[4]); W=lam+L+R; mul[1]=1; for(int g=2;g<20;g++) mul[g]=mul[g-1]*W; int e0=1,e1=min(R-1,lam-1); if(ac>5) e0=e1=atoi(av[5]); if(m=='X') e0=e1=0;
  for(int e=e0;e<=e1;e++){ key.clear(); vector<ui> c(lam+1); for(int i=0;i<=lam;i++) c[i]=1u<<i; top=m=='X'?lam:lam-1; if(m=='E'){ ui q=c[e]|c[lam]; c[e]=c[lam]=q; } gen(top,c,0); size_t n=key.size(); if(!n) continue; uf.resize(n); iota(uf.begin(),uf.end(),0); index_(); vector<bool> good(n,false);
    #define SEATS for(int g=1;g<=top;g++)
    for(size_t i=0;i<n;i++){ int x[20]; dec(key[i],x); int par[20],pl[20]; vector<int> adj[17]; auto add=[&](int g,int y){ int a=bit(y),b=bit(y+g); adj[a].push_back(b*32+g); adj[b].push_back(a*32+g); }; SEATS add(g,x[g]); if(m=='E') add(lam,e);
      int st[20],ns=0; ui sub[17]; st[ns++]=lam; par[lam]=-1; pl[lam]=0; for(int q=0;q<ns;q++) for(int t:adj[st[q]]) if((t&31)!=pl[st[q]]){ int y=t>>5; par[y]=st[q]; pl[y]=t&31; st[ns++]=y; } if(ns!=lam+1){ puts("not a tree"); return 1; }
      for(int j=0;j<=lam;j++) sub[j]=1u<<j; for(int q=ns-1;q>0;q--) sub[par[st[q]]]|=sub[st[q]]; if(m=='E'&&(sub[e]&((1u<<e)-1))) good[i]=true;
      for(int v=0;v<lam;v++){ int g=pl[v]; if(g>top) continue; ui G=sub[v]; for(int y=-L;y+g<=lam-1+R;y++) if((G>>bit(y)&1)!=(G>>bit(y+g)&1)){ if(y!=x[g]){ ui j=look(key[i]+mul[g]*(u)(y-x[g])); ui a=find(i),b=find(j); if(a!=b){ if(a<b) uf[b]=a; else uf[a]=b; } } break; } } }
    size_t comp=0; for(size_t i=0;i<n;i++) if(find(i)==i) comp++; if(m=='X') printf("X lam=%d L=%d R=%d trees=%zu components=%zu\n",lam,L,R,n,comp);
    else { vector<bool> g(n,false); for(size_t i=0;i<n;i++) if(good[i]) g[find(i)]=true; size_t dead=0; for(size_t i=0;i<n;i++) if(find(i)==i&&!g[i]){ if(!dead){ int x[20]; dec(key[i],x); printf("DEAD:"); SEATS printf(" %d:%d~%d",g,x[g],x[g]+g); puts(""); } dead++; } printf("E lam=%d L=%d R=%d e=%d trees=%zu components=%zu dead=%zu\n",lam,L,R,e,n,comp,dead); } fflush(stdout); } }
