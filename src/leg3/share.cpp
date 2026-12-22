// INSERT on random lines (v on 0): share of nodes q on which a bare leg of 3 can be hung with the old order kept.  ./share n lines seed
#include <bits/stdc++.h>
using namespace std; int n,N;mt19937 rng;int lo[40],hi[40];long bud;
static bool rec(int l,vector<int>&u){if(!l)return true;if(--bud<0)return false;vector<int>s(N-l+1);iota(s.begin(),s.end(),0);shuffle(s.begin(),s.end(),rng);for(int i:s)if(u[i]!=u[i+l]){auto w=u;int a=u[i],b=u[i+l];for(int&z:w)if(z==a)z=b;lo[l]=i;hi[l]=i+l;if(rec(l-1,w))return true;if(bud<0)return false;}return false;}
int main(int c,char**v){n=atoi(v[1]);N=n-1;int T=atoi(v[2]);rng.seed(atoi(v[3]));int M=N+3;double tot=0,g0=0;long lines=0;int zero=0;map<int,int>h;
 while(lines<T){vector<int>u(n);iota(u.begin(),u.end(),0);bud=3000;if(!rec(N,u))continue;lines++;vector<char>ok(n,0);
  for(int a=1;a<=M;a++)for(int b=a+1;b<=M;b++)for(int d=b+1;d<=M;d++){auto pos=[&](int s){if(s>=a)s++;if(s>=b)s++;if(s>=d)s++;return s;};unsigned long long us=0;bool good=true;for(int l=1;l<=N&&good;l++){int x=pos(hi[l])-pos(lo[l]);if(us>>x&1)good=false;us|=1ULL<<x;}if(!good)continue;
   int S[3]={a,b,d};do{unsigned long long w=us;int x=abs(S[0]-S[1]),y=abs(S[1]-S[2]);if(x==y||(w>>x&1)||(w>>y&1))continue;w|=1ULL<<x|1ULL<<y;int m=1;while(w>>m&1)m++;for(int i=0;i<n;i++)if(abs(pos(i)-S[0])==m)ok[i]=1;}while(next_permutation(S,S+3));}
  int k=0;for(char o:ok)k+=o;tot+=1.*k/n;g0+=k;zero+=k==0;}
 printf("nodes %d random lines %ld: share of q %.2f, nodes q per line %.1f, lines with none %d\n",n,lines,tot/lines,g0/lines,zero);}
