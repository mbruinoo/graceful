// rup.cpp: ./rup F.cnf F.drup : plain forward check that every clause of the proof follows by unit propagation and that the empty clause is reached. Shares nothing with the solver.
#include <bits/stdc++.h>
using namespace std;
vector<vector<int>> C;vector<vector<int>> W;vector<signed char> val;vector<int> tr;map<vector<int>,vector<int>> ix;
int I(int l){return 2*abs(l)+(l<0);}int V(int l){return l>0?val[l]:-val[-l];}
void set1(int l){val[abs(l)]=l>0?1:-1;tr.push_back(l);}
bool prop(size_t q){while(q<tr.size()){int f=-tr[q++];auto&w=W[I(f)];size_t j=0;for(size_t i=0;i<w.size();i++){int c=w[i];auto&k=C[c];if(k.empty())continue;
    if(k[0]==f)swap(k[0],k[1]);if(V(k[0])==1){w[j++]=c;continue;}bool mv=false;for(size_t t=2;t<k.size();t++)if(V(k[t])!=-1){swap(k[1],k[t]);W[I(k[1])].push_back(c);mv=true;break;}
    if(mv)continue;w[j++]=c;if(V(k[0])==-1){for(i++;i<w.size();i++)w[j++]=w[i];w.resize(j);return false;}set1(k[0]);}w.resize(j);}return true;}
bool dead=false;
void add(vector<int> c){sort(c.begin(),c.end());c.erase(unique(c.begin(),c.end()),c.end());for(size_t i=0;i<c.size();i++)if(binary_search(c.begin(),c.end(),-c[i]))return;
  auto key=c;stable_partition(c.begin(),c.end(),[](int l){return V(l)!=-1;});size_t q=tr.size();if(c.empty()||V(c[0])==-1){dead=true;return;}
  if(c.size()==1||V(c[1])==-1){if(V(c[0])==0)set1(c[0]);}
  if(c.size()>1){ix[key].push_back(C.size());W[I(c[0])].push_back(C.size());W[I(c[1])].push_back(C.size());C.push_back(c);}
  if(!prop(q))dead=true;}
int main(int a,char**v){ifstream f(v[1]);string s;int n=0,m;while(f>>s){if(s=="p"){f>>s>>n>>m;break;}getline(f,s);}W.resize(2*n+2);val.assign(n+1,0);vector<int> c;int x;while(f>>x){if(x)c.push_back(x);else{if(!dead)add(c);c.clear();}}
  ifstream g(v[2]);string l;long k=0;while(!dead&&getline(g,l)){istringstream i(l);string t;c.clear();bool del=false;while(i>>t){if(t=="d"){del=true;continue;}int y=stoi(t);if(y)c.push_back(y);}
    if(del){sort(c.begin(),c.end());auto it=ix.find(c);if(it!=ix.end()&&!it->second.empty()){int q=it->second.back();if(V(C[q][0])!=1&&V(C[q][1])!=1){it->second.pop_back();C[q].clear();}}continue;}
    k++;size_t q=tr.size();bool conf=false;for(int y:c){if(V(y)==1){conf=true;break;}if(!V(y))set1(-y);}if(!conf)conf=!prop(q);while(tr.size()>q){val[abs(tr.back())]=0;tr.pop_back();}
    if(!conf){printf("step %ld does not follow\n",k);return 1;}add(c);}
  puts(dead?"PROOF OK":"no contradiction reached");printf("%ld steps\n",k);return !dead;}
