// nineteen : all choices of one arc per sum with root's side 13, other side 6 (all of 3 edges), root (2 edges) at t, two
// nodes of 3 edges, ten leaves. For each t: choices by degree, those that are trees, those that are the 19-node branch.
#include <cstdio>
#include <vector>
#include <string>
#include <algorithm>
#include <map>
#include <set>
using namespace std;
const int F=13,G=6,S=18; int t,row[F],col[G],ci[S]; long cd,ct,cb; map<pair<int,int>,long> dp; set<string> shapes; long col0bad;
vector<int> adj[F+G];
string canon(int x,int p){vector<string>v;for(int y:adj[x])if(y!=p)v.push_back(canon(y,x));sort(v.rbegin(),v.rend());string r="(";for(auto&q:v)r+=q;return r+")";}
string target;
void done(){ int a=-1,b=-1; for(int i=0;i<F;i++)if(i!=t){ if(row[i]==2)return; if(row[i]==3){if(a<0)a=i;else if(b<0)b=i;else return;} else if(row[i]!=1)return;}
  if(row[t]!=2||b<0)return; cd++; dp[{a,b}]++;
  if(t==2 && !(ci[0]==0&&ci[1]==1&&ci[2]==2)) col0bad++;
  int p[F+G];for(int i=0;i<F+G;i++){p[i]=i;adj[i].clear();}
  auto fd=[&](int x){while(p[x]!=x)x=p[x];return x;};
  for(int s=0;s<S;s++){int x=fd(ci[s]),y=fd(F+s-ci[s]);if(x==y)return;p[x]=y;adj[ci[s]].push_back(F+s-ci[s]);adj[F+s-ci[s]].push_back(ci[s]);}
  ct++; string c=canon(t,-1); shapes.insert(c); if(c==target)cb++; }
int order_[S];
void rec(int k){ if(k==S){done();return;} int s=order_[k];
  for(int i=max(0,s-G+1);i<=min(F-1,s);i++){int j=s-i; if(col[j]==3||row[i]==(i==t?2:3))continue;
    row[i]++;col[j]++;ci[s]=i;
    int h=0,sum=0; for(int x=0;x<F;x++)if(x!=t&&row[x]>=2)h++;
    if(h<=2)rec(k+1); row[i]--;col[j]--; } }
string parse(const string&s,size_t&p){ // re-canonise
  vector<string>v;p++;while(s[p]=='(')v.push_back(parse(s,p));p++;sort(v.rbegin(),v.rend());string r="(";for(auto&q:v)r+=q;return r+")";}
int main(){ const char*nm[]={"((()((()())(()())))(()((()())(()()))))","((((()())(()()))())(((()())(()()))()))"};
  for(auto q:nm){size_t p=0;string s=q;target=parse(s,p);printf("%s -> %s nodes %zu used %d\n",q,target.c_str(),s.size()/2,(int)(p==s.size()));}
  for(int k=0;k<S;k++)order_[k]=k%2?S-1-k/2:k/2;
  for(t=0;t<F;t++){cd=ct=cb=col0bad=0;dp.clear();shapes.clear();rec(0);
    printf("slot %d: by degrees %ld, trees %ld (%zu shapes), the branch %ld; d-places:",t,cd,ct,shapes.size(),cb);
    if(cd<=2000000)for(auto&q:dp)printf(" (%d,%d)x%ld",q.first.first,q.first.second,q.second); if(t==2)printf(" | not (0,1,2) in column 0: %ld",col0bad); puts("");fflush(stdout);} }
