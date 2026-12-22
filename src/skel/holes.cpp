// holes TOP MAXPRINT < output of dirs : per skeleton, the choices of leaf numbers (free nodes = not v, not p; each up to TOP) in no cone; by plain filling of the box.
// Output: "skeleton lines L holes H of B : code code ..." with leaf numbers put in, smallest first.  GREEDY=1: also a small set of lines that already fills what is filled, one per line ("use N |slots").
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
struct Ln{string code,x;vector<int> a;vector<vector<int>> D;};
int main(int c,char**v){int TOP=atoi(v[1]),MP=atoi(v[2]);bool GR=getenv("GREEDY");string ln;map<string,vector<Ln>> M;vector<string> ord;
 if(getenv("ALL")){ifstream f(getenv("ALL"));while(getline(f,ln)){if(!M.count(ln))ord.push_back(ln);M[ln];}}
 while(getline(cin,ln)){if(ln.empty())continue;vector<string> f;size_t i=0,j;while((j=ln.find(" |",i))!=string::npos){f.push_back(ln.substr(i,j-i));i=j+2;}f.push_back(ln.substr(i));Ln L;L.code=f[0];L.x=f[1];auto vec=[](string s){vector<int> r;stringstream q(s);string e;while(getline(q,e,','))r.push_back(stoi(e));return r;};L.a=vec(f[2]);stringstream q(f[3]);string t;while(q>>t)L.D.push_back(vec(t.substr(0,t.find(':'))));string k;for(char h:f[0])if(!isdigit(h))k+=h;if(!M.count(k))ord.push_back(k);M[k].push_back(L);}
 vector<string> out(ord.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<ord.size();z++){string k=ord[z];auto&V=M[k];vector<int> par,st;int p=-1;for(char h:k){if(h=='('||h=='['){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);if(h=='[')p=par.size()-1;}else st.pop_back();}
  int s=par.size();vector<int> deg(s,0);for(int u=1;u<s;u++)deg[par[u]]++;vector<int> mn(s);for(int u=0;u<s;u++)mn[u]=u?(deg[u]?0:1):max(0,3-deg[0]);vector<int> fr;for(int u=1;u<s;u++)if(u!=p)fr.push_back(u);int d=fr.size();
  vector<vector<int>> au;{vector<int> q(s);iota(q.begin(),q.end(),0);do{bool ok=q[p]==p;for(int u=1;u<s&&ok;u++)if(par[q[u]]!=q[par[u]])ok=false;if(ok)au.push_back(q);}while(next_permutation(q.begin()+1,q.end()));}
  vector<long> mul(d);long B=1;for(int i=0;i<d;i++){mul[i]=B;B*=TOP-mn[fr[i]]+1;}vector<char> G(B,0);vector<vector<int>> cov;if(GR)cov.resize(V.size());vector<int> vis(B,-1);int tag=0;
  for(size_t i=0;i<V.size();i++){auto&L=V[i];if(L.a[0]!=mn[0]||L.a[p]!=mn[p])continue;for(auto&q:au){tag++;vector<int> a(s);for(int u=0;u<s;u++)a[q[u]]=L.a[u];vector<array<int,8>> D;for(auto&e:L.D){array<int,8> r{};vector<int> b(s);for(int u=0;u<s;u++)b[q[u]]=e[u];for(int j=0;j<d;j++)r[j]=b[fr[j]];D.push_back(r);}
     long id=0;bool in=true;for(int j=0;j<d;j++){int y=a[fr[j]];if(y>TOP)in=false;id+=(y-mn[fr[j]])*mul[j];}if(!in||vis[id]==tag)continue;vector<long> S={id};vis[id]=tag;while(S.size()){long e=S.back();S.pop_back();G[e]=1;if(GR)cov[i].push_back(e);for(auto&r:D){long f=0;bool ok=true;for(int j=0;j<d;j++){int w=(e/mul[j])%(TOP-mn[fr[j]]+1)+r[j];if(w>TOP-mn[fr[j]]){ok=false;break;}f+=w*mul[j];}if(ok&&vis[f]!=tag){vis[f]=tag;S.push_back(f);}}}}}
  vector<pair<int,long>> H;for(long e=0;e<B;e++)if(!G[e]){int t=0;for(int j=0;j<d;j++)t+=(e/mul[j])%(TOP-mn[fr[j]]+1);H.push_back({t,e});}sort(H.begin(),H.end());
  string o=k+" lines "+to_string(V.size())+" holes "+to_string(H.size())+" of "+to_string(B)+" :";for(size_t i=0;i<H.size()&&(int)i<MP;i++){vector<int> a=mn;for(int j=0;j<d;j++)a[fr[j]]=(H[i].second/mul[j])%(TOP-mn[fr[j]]+1)+mn[fr[j]];string r=" ";int u=0;for(char h:k){r+=h;if(h=='('||h=='[')r+=to_string(a[u++]);}o+=r;}o+="\n";
  if(GR){vector<char> C(B,0);while(true){size_t b=0;long bs=0;for(size_t i=0;i<V.size();i++){if((long)cov[i].size()<=bs)continue;long n=0;for(long e:cov[i])n+=!C[e];if(n>bs){bs=n;b=i;}}if(!bs)break;for(long e:cov[b])C[e]=1;o+="use "+V[b].code+" |"+V[b].x+"\n";}}
  out[z]=o;}
 for(auto&o:out)cout<<o;}
