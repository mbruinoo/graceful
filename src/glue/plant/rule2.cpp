// Rule 2 with any number of leaves at the root. T = T0 with j leaves hung on the root, T0 with m edges and no leaf at the root, n = m+1+j nodes.
//   L(T) = (j+1)! E_n(T0),   L(T planted) = j! (E_(n-1)(T0) + D_n(T0)),
// E_n: numbers and lengths are the same set in 1..n.  D_n: they differ in one place, b (a number, not a length) and a (a length, not a number) with a+b = n+1; or, n odd, they agree and miss (n+1)/2.
// So rule 2 is  n (E_(n-1) + D_n) >= (n-m) E_n.  All rooted trees T0 with m edges without a leaf at the root, n = m+1..Nmax.
// g++ -O2 -std=c++17 -o rule2 rule2.cpp; ./rule2 m Nmax [show]   (ODD=1: only T0 in which every node but the root has odd degree; TREE=s: only the tree s)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; vector<int> par; int m,NN; vector<long> e,D,mid; int num[32];
// nodes in preorder; twins (equal leaves with one parent) are numbered in rising order and multiplied back
vector<char> twin; double mult;
void rec(int i,U P,U Q){ if(i>m){if(P==Q){int t=63-__builtin_clzll(P);e[t]++;for(int n=t|1;n<=NN;n+=2)if(!(P>>((n+1)/2)&1))mid[n]++;}
  else if(__builtin_popcountll(P&~Q)==1){int b=__builtin_ctzll(P&~Q),a=__builtin_ctzll(Q&~P),n=a+b-1,t=63-__builtin_clzll(P|Q);if(n>=t&&n<=NN)D[n]++;}return;} if(__builtin_popcountll(P&~Q)>m-i+2)return;
 int p=num[par[i]];
 for(int v=twin[i]?num[i-1]+1:1;v<=NN;v++){if(P>>v&1)continue;int d=abs(v-p);if(Q>>d&1)continue;U P2=P|1ull<<v;num[i]=v;rec(i+1,P2,Q|1ull<<d);}}
int main(int c,char**a){m=atoi(a[1]);NN=atoi(a[2]);bool show=c>3; long trees=0,bad=0,zero=0;double w=1e9;string ws;
 // level sequences of rooted trees, one per isomorphism class: canonical by sorted strings
 map<string,int> seen; vector<vector<string>> T(m+2);T[1]={"()"};
 for(int n=2;n<=m+1&&!getenv("TREE");n++){function<void(int,int,int,string)> go=[&](int left,int s,int idx,string acc){if(!left){T[n].push_back("("+acc+")");return;}for(int t=min(left,s);t>=1;t--)for(int k=(t==s?idx:0);k<(int)T[t].size();k++)go(left-t,t,k,acc+T[t][k]);};go(n-1,n-1,0,"");}
 if(getenv("TREE"))T[m+1]={getenv("TREE")};
 for(auto&s:T[m+1]){par.assign(1,-1);vector<int>st={0};vector<int>deg(1,0);bool leaf0=false;for(size_t i=1;i+1<s.size();i++)if(s[i]=='('){par.push_back(st.back());deg[st.back()]++;deg.push_back(1);st.push_back(par.size()-1);}else st.pop_back();
  vector<int>ch(m+1,0);for(int i=1;i<=m;i++)ch[par[i]]++;for(int i=1;i<=m;i++)if(!par[i]&&!ch[i])leaf0=true;if(leaf0)continue;trees++;
  twin.assign(m+1,0);mult=1;int run=1;for(int i=2;i<=m;i++){if(par[i]==par[i-1]&&!ch[i]&&!ch[i-1]){twin[i]=1;mult*=++run;}else run=1;}
  bool odd=true;for(int i=1;i<=m;i++)if(deg[i]%2==0)odd=false;
  if(getenv("ODD")&&!odd){trees--;continue;}
  e.assign(64,0);D.assign(64,0);mid.assign(64,0);rec(1,1,1);double E=0;if(show)printf("%s%s\n",s.c_str(),odd?" ODD":"");
  for(int n=m;n<=NN;n++){double E1=E;E+=e[n];if(n==m||(getenv("ODD")&&n%2))continue;double X=D[n]+mid[n],r=E?n*(E1+X)/((n-m)*E):1e9,ro=E?(E1+X)/E:1e9;if(show)printf("  n=%d E %.0f E' %.0f D %.0f ratio %.4f\n",n,E,E1,X,r);
   if(E&&E1+X==0){zero++;printf("  ZERO %s n=%d\n",s.c_str(),n);} if(r<1-1e-12){bad++;if(bad<15)printf("  BELOW %s n=%d j=%d E %.0f E' %.0f D %.0f ratio %.4f\n",s.c_str(),n,n-1-m,E,E1,X,r);}if(r<w)w=r,ws=s+" n="+to_string(n);(void)ro;}}
 printf("m=%d n<=%d trees %ld: rule 2 below %ld, planted zero %ld, least ratio %.4f %s\n",m,NN,trees,bad,zero,w,ws.c_str());}
