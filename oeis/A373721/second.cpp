// Second method, sharing no code with recount.cpp: node-by-node assignment.
// Nodes are taken in depth-first order from the root (root on 0, big branches first); each node gets any
// unused label whose difference to its parent is unused. Pruning: (1) every unused difference d must still fit
// between two labels x, x+d of which at least one is unused; (2) equal leaves at one parent get increasing
// labels. No largest-difference branching, no randomness, no complement trick.
// stdin: lines "F root par1 par2 ... parn" (1-based, 0 = none). Prints one line per input: YES/NO nodes-visited.
#include <iostream>
#include <sstream>
#include <vector>
#include <string>
#include <cstdlib>
#include <algorithm>
using namespace std;
struct Search{
  int n,root;vector<vector<int>> g;vector<int> order,parent,label;vector<bool> usedL,usedD,isLeaf;
  vector<int> open;long visits=0;
  int size(int v,int p){int s=1;for(int w:g[v])if(w!=p)s+=size(w,v);return s;}
  void walk(int v,int p){order.push_back(v);parent[v]=p;vector<pair<int,int>> k;
    for(int w:g[v])if(w!=p)k.push_back({-size(w,v),w});
    sort(k.begin(),k.end());for(auto&x:k)walk(x.second,v);}
  bool room(){ // necessary condition (1); a used label only helps if its node still has unlabelled children
    for(int d=1;d<n;d++)if(!usedD[d]){bool ok=false;
      for(int x=0;x+d<n&&!ok;x++){int a=owner[x],b=owner[x+d];
        ok=(a<0&&b<0)||(a<0&&open[b]>0)||(b<0&&open[a]>0);}
      if(!ok)return false;}
    return true;}
  vector<int> owner;
  bool rec(size_t i){
    visits++;if(i==order.size())return true;if(!room())return false;
    int v=order[i],p=parent[v],lo=0;
    if(isLeaf[v]&&i&&isLeaf[order[i-1]]&&parent[order[i-1]]==p&&order[i-1]!=root)lo=label[order[i-1]]+1;
    for(int l=lo;l<n;l++){if(usedL[l])continue;int d=abs(l-label[p]);if(usedD[d])continue;
      usedL[l]=usedD[d]=true;label[v]=l;owner[l]=v;open[p]--;
      bool r=rec(i+1);
      if(r)return true;
      usedL[l]=usedD[d]=false;owner[l]=-1;open[p]++;}
    return false;}
  bool run(){order.clear();parent.assign(n,-1);walk(root,-1);label.assign(n,-1);owner.assign(n,-1);
    usedL.assign(n,false);usedD.assign(n,false);isLeaf.resize(n);open.resize(n);
    for(int v=0;v<n;v++){isLeaf[v]=g[v].size()==1;open[v]=g[v].size()-(v!=root);}
    label[root]=0;usedL[0]=true;owner[0]=root;
    bool r=rec(1);
    if(r){vector<bool> s(n,false);for(int v=0;v<n;v++)if(v!=root){int d=abs(label[v]-label[parent[v]]);if(!d||s[d]){cerr<<"BAD\n";exit(3);}s[d]=true;}}
    return r;}
};
int main(){string line;while(getline(cin,line)){istringstream in(line);string t;in>>t;if(t!="F")continue;
  Search s;in>>s.root;s.root--;vector<int> p;int x;while(in>>x)p.push_back(x);s.n=p.size();s.g.resize(s.n);
  for(int i=0;i<s.n;i++)if(p[i]){s.g[i].push_back(p[i]-1);s.g[p[i]-1].push_back(i);}
  bool r=s.run();cout<<(r?"YES ":"NO ")<<s.visits<<" "<<line<<endl;}}
