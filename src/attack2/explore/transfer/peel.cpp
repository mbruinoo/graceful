// peel.cpp -- buildability test by leaf removal (reverse of Lemma IC insertion).
// Input: one placement per line: "m a1 b1 a2 b2 ... am bm" (labels 0..m, graceful).
// A leaf g with bracket length r is removable iff the brackets passing strictly over g
// are exactly the lengths r+1..m; removing it closes up the labels above g.
// Output per line:  "B <how>"  buildable (how = greedy try index, or "dfs"),
//                   "N <m_min>" greedy and DFS (budget) both stuck; m_min = smallest size reached,
//                   "U <m_min>" undecided (DFS budget exhausted).
// Usage: ./peel [restarts=20] [dfs_budget=200000] [policy=rand|long|short]
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> E;
static mt19937_64 rng(12345);
string policy="rand";

bool graceful(const E& e){int m=e.size();vector<char>s(m+1,0);for(auto&p:e){int d=abs(p.first-p.second);if(d<1||d>m||s[d])return false;s[d]=1;}return true;}

// list of (label, length) of removable leaves
vector<pair<int,int>> removable(const E& e){
  int m=e.size(); vector<int> deg(m+1,0), nb(m+1,-1);
  for(auto&p:e){deg[p.first]++;deg[p.second]++;nb[p.first]=p.second;nb[p.second]=p.first;}
  vector<pair<int,int>> out;
  for(int g=0;g<=m;g++){ if(deg[g]!=1) continue; int r=abs(g-nb[g]);
    int cnt=0; bool ok=true;
    for(auto&p:e){int lo=min(p.first,p.second),hi=max(p.first,p.second);
      if(lo<g&&g<hi){ if(hi-lo<r){ok=false;break;} cnt++; } }
    if(ok&&cnt==m-r) out.push_back({g,r});
  }
  return out;
}
E removeLeaf(const E& e,int g){E f;f.reserve(e.size());for(auto&p:e){if(p.first==g||p.second==g)continue;int a=p.first>g?p.first-1:p.first,b=p.second>g?p.second-1:p.second;f.push_back({a,b});}return f;}

int greedy(E e){ // returns smallest m reached (1 = success)
  while(e.size()>1){ auto R=removable(e); if(R.empty()) return e.size();
    pair<int,int> c;
    if(policy=="long") c=*max_element(R.begin(),R.end(),[](auto&x,auto&y){return x.second<y.second;});
    else if(policy=="short") c=*min_element(R.begin(),R.end(),[](auto&x,auto&y){return x.second<y.second;});
    else c=R[rng()%R.size()];
    e=removeLeaf(e,c.first);
  }
  return 1;
}
unordered_set<string> dead; long long budget; int mmin;
string key(E e){for(auto&p:e) if(p.first>p.second) swap(p.first,p.second); sort(e.begin(),e.end()); string s; for(auto&p:e){s+=to_string(p.first);s+=',';s+=to_string(p.second);s+=';';} return s;}
int dfs(const E& e){ // 1 success, 0 fail, -1 budget
  if(e.size()<=1) return 1; if((int)e.size()<mmin) mmin=e.size();
  string k=key(e); if(dead.count(k)) return 0; if(--budget<0) return -1;
  auto R=removable(e); bool unk=false;
  for(auto&c:R){int r=dfs(removeLeaf(e,c.first)); if(r==1) return 1; if(r<0) unk=true;}
  if(unk) return -1; dead.insert(k); return 0;
}
int main(int argc,char**argv){
  int restarts=argc>1?atoi(argv[1]):20; long long B=argc>2?atoll(argv[2]):200000; if(argc>3) policy=argv[3];
  string line;
  while(getline(cin,line)){
    if(line.empty()||line[0]=='#'){cout<<line<<"\n";continue;}
    istringstream is(line); int m; is>>m; E e(m); for(auto&p:e) is>>p.first>>p.second;
    if(!graceful(e)){cout<<"NOTGRACEFUL\n";continue;}
    int best=m+1, okat=-1;
    for(int t=0;t<restarts;t++){ string sp=policy; if(t==1) policy="long"; if(t==2) policy="short";
      int r=greedy(e); policy=sp; best=min(best,r); if(r==1){okat=t;break;} }
    if(okat>=0){cout<<"B "<<okat<<"\n";continue;}
    dead.clear(); budget=B; mmin=m+1; int r=dfs(e);
    if(r==1) cout<<"B dfs\n"; else if(r==0) cout<<"N "<<min(best,mmin)<<"\n"; else cout<<"U "<<min(best,mmin)<<"\n";
    cout.flush();
  }
}
