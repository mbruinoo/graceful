// dirs MAXSET < lines "code |slots" (format of src/ready/cert) : for each line the base (leaf numbers) and every direction (leaves added per node when one clean set
// is doubled), clean sets of up to MAXSET leaves not on v or p, with one clean set as witness.  Output: "code |slots | base | dir:set ; dir:set ..."
// A sum over the set of (leaf under arc) - (own arc shorter) must vanish for every length: joined by random 64-bit hashes, then checked exactly.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int main(int c,char**v){int MX=atoi(v[1]);ios::sync_with_stdio(false);string ln;mt19937_64 R(7);vector<u64> W(400);for(auto&w:W)w=R();
 while(getline(cin,ln)){size_t bar=ln.find(" |");if(bar==string::npos)continue;string code=ln.substr(0,bar),x=ln.substr(bar+2);{size_t b=x.find(" |");if(b!=string::npos)x=x.substr(0,b);}
  vector<int> par,st;int p=-1;for(char ch:code){if(ch=='('||ch=='['){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);if(ch=='[')p=par.size()-1;}else if(ch==')'||ch==']')st.pop_back();}
  int s=par.size();vector<int> X(s);vector<vector<int>> L(s);stringstream ss(x);string t;for(int u=0;u<s;u++){ss>>t;size_t k=t.find(':');X[u]=stoi(t.substr(0,k));string r=t.substr(k+1);stringstream q(r);string e;while(getline(q,e,','))L[u].push_back(stoi(e));}int y;ss>>y;
  vector<pair<int,int>>E;for(int u=1;u<s;u++)E.push_back({X[par[u]],X[u]});for(int u=0;u<s;u++)for(int q:L[u])E.push_back({X[u],q});E.push_back({X[p],y});int N=E.size();vector<int> a(N+1,-1);bool ok=X[0]==0;set<int> sl;for(auto&e:E){int l=abs(e.first-e.second);if(l<1||l>N||a[l]>=0){ok=false;break;}a[l]=min(e.first,e.second);sl.insert(e.first);sl.insert(e.second);}
  if(ok)ok=(int)sl.size()==N+1&&*sl.rbegin()==N&&*sl.begin()==0;int ye=abs(y-X[p]);if(ok)for(int l=1;l<=N;l++)if((a[l]<y&&y<a[l]+l)!=(l>ye))ok=false;if(!ok){cerr<<"bad "<<ln<<"\n";continue;}
  struct F{int q,e,u;u64 h;};vector<F>A;for(int u=1;u<s;u++)if(u!=p)for(int q:L[u]){int e=abs(q-X[u]);u64 h=0;for(int l=1;l<=N;l++)h+=(u64)(long long)((a[l]<q&&q<a[l]+l)-(e<l))*W[l];A.push_back({q,e,u,h});}
  int n=A.size();map<vector<int>,vector<int>> V;auto put=[&](vector<int> D){sort(D.begin(),D.end());for(size_t i=1;i<D.size();i++)if(D[i]==D[i-1])return;vector<int>d(s,0);for(int i:D)d[A[i].u]++;if(V.count(d))return;
    for(int l=1;l<=N;l++){int z=0;for(int i:D)z+=(a[l]<A[i].q&&A[i].q<a[l]+l)-(A[i].e<l);if(z)return;}vector<int> q;for(int i:D)q.push_back(A[i].q);V[d]=q;};
  unordered_map<u64,vector<array<int,2>>> P;unordered_map<u64,vector<array<int,3>>> T;
  for(int i=0;i<n;i++){if(!A[i].h)put({i});for(int j=0;j<i;j++){if(MX>=2&&A[i].h+A[j].h==0)put({i,j});auto&w=P[A[i].h+A[j].h];if(w.size()<40)w.push_back({i,j});}}
  if(MX>=3)for(int i=0;i<n;i++){auto it=P.find(-A[i].h);if(it!=P.end())for(auto&q:it->second)put({i,q[0],q[1]});}
  if(MX>=4)for(auto&kv:P){auto it=P.find(-kv.first);if(it!=P.end())for(auto&q:kv.second)for(auto&r:it->second)put({q[0],q[1],r[0],r[1]});}
  if(MX>=5){for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){auto&w=T[A[i].h+A[j].h+A[k].h];if(w.size()<12)w.push_back({i,j,k});}
   for(auto&kv:T){auto it=P.find(-kv.first);if(it!=P.end())for(auto&q:kv.second)for(auto&r:it->second)put({q[0],q[1],q[2],r[0],r[1]});if(MX>=6){auto jt=T.find(-kv.first);if(jt!=T.end())for(auto&q:kv.second)for(auto&r:jt->second)put({q[0],q[1],q[2],r[0],r[1],r[2]});}}}
  // drop directions that are sums of two others
  vector<vector<int>> K;for(auto&kv:V){bool red=false;for(auto&o:V){if(o.first==kv.first)continue;vector<int> d(s);bool g=true;for(int u=0;u<s;u++){d[u]=kv.first[u]-o.first[u];if(d[u]<0)g=false;}if(g&&V.count(d)){red=true;break;}}if(!red)K.push_back(kv.first);}
  cout<<code<<" |"<<x<<" |";for(int u=0;u<s;u++)cout<<(u?",":" ")<<L[u].size();cout<<" |";for(auto&d:K){cout<<" ";for(int u=0;u<s;u++)cout<<(u?",":"")<<d[u];cout<<":";auto&q=V[d];for(size_t i=0;i<q.size();i++)cout<<(i?",":"")<<q[i];}cout<<"\n";}
}
