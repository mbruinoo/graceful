// Separate checker, written from the definitions only; shares no code with solve.h or trees.h.
#include <cstdlib>
#include <vector>
#include <algorithm>
// lev: levels in preorder, root 1; x: slots.  Returns true if x is a graceful labelling with the root on 0 (and, for y >= 0, taking leaf y out and closing its slot leaves a graceful labelling).
static bool graceful(const std::vector<std::pair<int,int>>&e,int nodes){std::vector<char>len(nodes,0);if((int)e.size()!=nodes-1)return false;for(auto&q:e){int d=std::abs(q.first-q.second);if(d<1||d>nodes-1||len[d])return false;len[d]=1;}return true;}
bool chkLine(const signed char*lev,const int*x,int n,int y){
 std::vector<char>slot(n,0);for(int i=0;i<n;i++){if(x[i]<0||x[i]>=n||slot[x[i]])return false;slot[x[i]]=1;}if(x[0]!=0||lev[0]!=1)return false;
 std::vector<std::pair<int,int>>e;std::vector<int>pa(n,-1);for(int i=1;i<n;i++){int j=i-1;while(j>=0&&lev[j]>=lev[i])j--;if(j<0||lev[j]!=lev[i]-1)return false;pa[i]=j;e.push_back({x[j],x[i]});}
 if(!graceful(e,n))return false;
 if(y>=0){if(y==0)return false;for(int i=0;i<n;i++)if(pa[i]==y)return false;std::vector<std::pair<int,int>>f;for(int i=1;i<n;i++)if(i!=y){int a=x[i],b=x[pa[i]];if(a>x[y])a--;if(b>x[y])b--;f.push_back({a,b});}if(!graceful(f,n-1))return false;}
 return true;}
// Is lev the canonical name of its rooted tree: the subtrees below every node in non-increasing lexicographic order?
bool chkCanon(const signed char*lev,int n){
 if(lev[0]!=1)return false;for(int i=1;i<n;i++)if(lev[i]<2||lev[i]>lev[i-1]+1)return false;
 for(int i=1;i<n;i++){int j=i-1;while(lev[j]>lev[i])j--;if(lev[j]!=lev[i])continue;int ei=i+1;while(ei<n&&lev[ei]>lev[i])ei++;if(std::lexicographical_compare(lev+j,lev+i,lev+i,lev+ei))return false;}
 return true;}
bool chkLess(const signed char*a,const signed char*b,int n){return std::lexicographical_compare(a,a+n,b,b+n);}
