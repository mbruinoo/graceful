// Complete lists, by the plainest backtracking (edges by sum 0,1,2,...), sharing nothing with wide.h. lists < words ; prints "word|places" of every α-labelling, spine first, then leaves by step
#include <cstdio>
#include <string>
#include <vector>
#include <iostream>
using namespace std;
int n,L;vector<pair<int,int>>E;vector<int>side,p;vector<vector<int>>at;vector<char>used;string w;
void go(int s){if(s==(int)E.size()){for(int x=0;x<n;x++)if(p[x]<0)return;printf("%s|",w.c_str());for(int x=0;x<n;x++)printf("%d ",p[x]);puts("");return;}
  for(size_t e=0;e<E.size();e++)if(!used[e]){int a=E[e].first,b=E[e].second;if(side[a])swap(a,b);
    for(int i=0;i<=s;i++){int j=s-i;if(i>=(int)at[0].size()||j>=(int)at[1].size())continue;bool pa=p[a]<0,pb=p[b]<0;
      if(pa?at[0][i]>=0:p[a]!=i)continue;if(pb?at[1][j]>=0:p[b]!=j)continue;
      p[a]=i;at[0][i]=a;p[b]=j;at[1][j]=b;used[e]=1;
      bool ok=true;for(size_t f=0;f<E.size()&&ok;f++)if(!used[f]&&p[E[f].first]>=0&&p[E[f].second]>=0&&p[E[f].first]+p[E[f].second]<=s)ok=false;
      if(ok)go(s+1);used[e]=0;if(pa){p[a]=-1;at[0][i]=-1;}if(pb){p[b]=-1;at[1][j]=-1;}}}}
int main(){while(cin>>w){L=w.size();E.clear();side.clear();for(int i=0;i<L;i++)side.push_back(i%2);n=L;for(int i=0;i+1<L;i++)E.push_back({i,i+1});for(int i=0;i<L;i++)if(w[i]=='1'){E.push_back({i,n++});side.push_back(1-i%2);}
  int c[2]={0,0};for(int x:side)c[x]++;at.assign(2,{});at[0].assign(c[0],-1);at[1].assign(c[1],-1);p.assign(n,-1);used.assign(E.size(),0);go(0);}}
