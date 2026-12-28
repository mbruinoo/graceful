// Candidate (a)/(b) on random trees of 50-100 nodes: a graceful labelling with v on 0 (then the longest edge is at v).
// Randomised growth search, longest edge first (the method of ../exhaust/solve.h). ./bigv TREES
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int M=atoi(v[1]);mt19937 r(c>2?atoi(v[2]):1);int ok=0,open_=0;
 for(int it=0;it<M;it++){int n=50+r()%51,N=n-1,root;vector<vector<int>>nb(n);for(int i=1;i<n;i++){int p=r()%i;nb[i].push_back(p);nb[p].push_back(i);}root=r()%n;
  vector<int>par(n,-1),h(n,0),ord{root};for(size_t k=0;k<ord.size();k++){int u=ord[k];for(int w:nb[u])if(w!=par[u]){par[w]=u;ord.push_back(w);}}for(int k=n-1;k>0;k--)h[par[ord[k]]]=max(h[par[ord[k]]],h[ord[k]]+1);
  bool found=false;
  for(int t=0;t<600&&!found;t++){vector<int>lab(n,-1),at(n,-1),placed{root};lab[root]=0;at[0]=root;long budget=(t<400?30:300)*n;
   function<bool(int)> go=[&](int l){if(!l)return true;if(--budget<0)return false;vector<array<int,3>>mv;
    for(int u:placed)for(int w:nb[u])if(lab[w]<0)for(int q:{lab[u]-l,lab[u]+l})if(q>=0&&q<=N&&at[q]<0)mv.push_back({(h[w]?100:0)+int(r()%(t%3==0?250:t%3==1?120:16)),w,q});
    sort(mv.rbegin(),mv.rend());for(auto&m:mv){int w=m[1],q=m[2];lab[w]=q;at[q]=w;placed.push_back(w);if(go(l-1))return true;placed.pop_back();lab[w]=-1;at[q]=-1;if(budget<0)return false;}return false;};
   found=go(N);
   if(found){set<int>d,s;for(int i=0;i<n;i++){s.insert(lab[i]);if(i!=root)d.insert(abs(lab[i]-lab[par[i]]));}if((int)d.size()!=N||(int)s.size()!=n||lab[root]!=0){puts("BAD");return 1;}}}
  if(it%10==9){printf("done %d\n",it+1);fflush(stdout);} if(found)ok++;else{open_++;printf("open: n=%d tree %d\n",n,it);}}
 printf("%d random (tree, v) of 50 to 100 nodes: %d with v on 0, %d open\n",M,ok,open_);}
