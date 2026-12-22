// lines.cpp N : every graceful line of every tree on N nodes (slots 0..N-1, lengths 1..N-1 once, a tree). Own code, from the definitions.
// Root = the node on slot 0.  Prints distinct records:
//  G code            some line of (T,v) with v on 0                H code   some such line has a throat
//  P code            y marked []: some such line in which leaf y, not on v, comes off alone (removing it, slots closed, leaves a graceful line)
//  Q code k          k = number of (line, leaf of y's kind) pairs for that code
//  BAD ...           a throat line with v on 0, not a star, with a leaf of v next to the throat (WRITEUP sec 4: never)
//  BAD2              v on 0 in a throat line, depth of v != (nodes at even distance) - 1
//  DBL k line        doubling a leg of 2 in place (k copies as neighbours, any matching) gave a graceful line (WRITEUP sec 6 dead end: never)
#include <bits/stdc++.h>
using namespace std;
int n,N,pr[20],lo[20];vector<int> ad[20];set<string>G,H,P;map<string,long>Q;long L=0,bad=0,bad2=0,dbl[6]={0},legs=0;
int f(int x){while(pr[x]!=x)x=pr[x];return x;}
string code(int u,int p,int m){vector<string>c;for(int w:ad[u])if(w!=p)c.push_back(code(w,u,m));sort(c.begin(),c.end());string s=u==m?"[":"(";for(auto&x:c)s+=x;return s+(u==m?"]":")");}
bool graceful(vector<pair<int,int>>&e){int m=e.size();unsigned s=0;for(auto&x:e){int d=abs(x.first-x.second);if(d<1||d>m||(s>>d&1))return false;s|=1u<<d;}return true;}
bool star(){return (int)ad[0].size()==N;}
void doubling(){ if(n>12)return;
 for(int q=0;q<n;q++)for(int b:ad[q])if(ad[b].size()==2){int e=ad[b][0]==q?ad[b][1]:ad[b][0];if(ad[e].size()!=1)continue;legs++;
  for(int k=2;k<=4;k++){auto mp=[&](int x){return x+(x>b?k-1:0)+(x>e?k-1:0);};vector<pair<int,int>>E;
   for(int l=1;l<=N;l++){int x=lo[l],y=x+l;if(x==b||y==b)continue;E.push_back({mp(x),mp(y)});}
   vector<int>s(k);iota(s.begin(),s.end(),0);size_t z=E.size();
   do{E.resize(z);for(int i=0;i<k;i++){E.push_back({mp(q),mp(b)+i});E.push_back({mp(b)+i,mp(e)+s[i]});}
    if(graceful(E)){if(dbl[k]++<3){printf("DBL %d q%d b%d e%d :",k,q,b,e);for(int l=N;l;l--)printf(" %d-%d",lo[l],lo[l]+l);printf("  ->");for(auto&x:E)printf(" %d-%d",min(x.first,x.second),max(x.first,x.second));puts("");}}
   }while(next_permutation(s.begin(),s.end()));}}}
void leaf(){L++;for(int i=0;i<n;i++)ad[i].clear();for(int l=1;l<=N;l++){ad[lo[l]].push_back(lo[l]+l);ad[lo[l]+l].push_back(lo[l]);}
 doubling(); G.insert(code(0,-1,-1));
 for(int g=1;g<n;g++){bool t=true;for(int l=1;l<=N&&t;l++)t=lo[l]<g&&lo[l]+l>=g;if(!t)continue;H.insert(code(0,-1,-1));
  if(!star())for(int x:{g-1,g})if(x&&ad[x].size()==1&&ad[x][0]==0){bad++;}
  int ev=0;function<void(int,int,int)>r=[&](int u,int p,int d){ev+=!(d&1);for(int w:ad[u])if(w!=p)r(w,u,d+1);};r(0,-1,0);if(g-1!=ev-1)bad2++;}
 for(int y=1;y<n;y++)if(ad[y].size()==1&&ad[y][0]!=0){vector<pair<int,int>>E;for(int l=1;l<=N;l++){int a=lo[l],b=a+l;if(a==y||b==y)continue;E.push_back({a-(a>y),b-(b>y)});}
  if(graceful(E)){string c=code(0,-1,y);P.insert(c);Q[c]++;}}}
void rec(int l){if(!l){leaf();return;}for(int i=0;i+l<n;i++){int x=f(i),y=f(i+l);if(x==y)continue;pr[x]=y;lo[l]=i;rec(l-1);pr[x]=x;}}
int main(int c,char**v){n=atoi(v[1]);N=n-1;for(int i=0;i<n;i++)pr[i]=i;rec(N);
 for(auto&x:G)printf("G %s\n",x.c_str());for(auto&x:H)printf("H %s\n",x.c_str());for(auto&x:Q)printf("Q %s %ld\n",x.first.c_str(),x.second);
 printf("S n %d lines %ld BAD %ld BAD2 %ld legs2 %ld DBL2 %ld DBL3 %ld DBL4 %ld\n",n,L,bad,bad2,legs,dbl[2],dbl[3],dbl[4]);}
