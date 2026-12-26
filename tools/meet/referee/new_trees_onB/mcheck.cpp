// Condition (M): statements alpha, beta and Lemma 3 of new_trees_B_26dec.md, every word. Usage: mcheck nmin nmax
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <set>
using namespace std; typedef long long ll;
struct T{int n,sz[2];vector<int> side,deg,sp;};
static T build(const string&w){T t;int L=w.size();t.sz[0]=t.sz[1]=0;auto add=[&](int s,int d){t.side.push_back(s);t.deg.push_back(d);t.sz[s]++;return (int)t.side.size()-1;};
 for(int i=0;i<L;i++){int s=i&1;int d=(i>0)+(i<L-1)+(w[i]!='0');t.sp.push_back(add(s,d));if(w[i]=='1')add(s^1,1);if(w[i]=='2'){add(s^1,2);add(s,1);}}
 t.n=t.side.size();return t;}
// a on P, b on Q (places from the bottom). returns: 0 not excluded, 1 excluded, -1 forcing conflict
static int excluded(const T&t,int P,int Q){map<int,int>k;int L=t.sp.size();bool bad=false;
 auto put=[&](int v,int p){auto it=k.find(v);if(it!=k.end()){if(it->second!=p)bad=true;return;}for(auto&e:k)if(t.side[e.first]==t.side[v]&&e.second==p)bad=true;k[v]=p;};
 put(t.sp[0],P);put(t.sp[L-1],Q);
 for(int e=0;e<2;e++){int x=e?L-1:0,st=e?-1:1,p=e?Q:P;int v=t.sp[x];if(t.deg[v]!=1)continue;int s=t.side[v];
  for(int top=0;top<2;top++)if(p==(top?t.sz[s]-1:0)){int u=t.sp[x+st];put(u,top?t.sz[s^1]-1:0);if(t.deg[u]==2){int z=t.sp[x+2*st];put(z,top?t.sz[s]-2:1);}}}
 if(bad)return -1;
 int tot=0;for(int s=0;s<2;s++){int unk2=0,unko=0,s2=0,so=0;for(int v=0;v<t.n;v++)if(t.side[v]==s){auto it=k.find(v);bool two=t.deg[v]==2;if(it==k.end())(two?unk2:unko)++;else (two?s2:so)+=it->second;}
  int all=t.sz[s]*(t.sz[s]-1)/2;if(!unk2)tot+=s2;else if(!unko)tot+=all-so;else return 0;}
 return ((tot-(t.sz[0]-1)*(t.sz[1]-1))&1)?1:0;}
static bool M(const string&w){T t=build(w);int L=w.size();set<int>nf;nf.insert(t.sp[0]);nf.insert(t.sp[L-1]);if(t.deg[t.sp[0]]==1){nf.insert(t.sp[1]);nf.insert(t.sp[2]);}if(t.deg[t.sp[L-1]]==1){nf.insert(t.sp[L-2]);nf.insert(t.sp[L-3]);}
 bool k[2][2]={};for(int v=0;v<t.n;v++)if(!nf.count(v))k[t.side[v]][t.deg[v]!=2]=1;return (k[0][0]&&k[0][1])||(k[1][0]&&k[1][1]);}
static bool one(const string&m){for(char c:m)if(c!='1')return false;return true;}
static bool alt(const string&m){for(size_t i=0;i<m.size();i++){if(m[i]=='1')return false;if(i&&m[i]==m[i-1])return false;}return true;}
ll words,holds,wa,wb,wl,pairs,cat;int N;
static void leaf(const string&w){words++;bool m=M(w);holds+=m;int L=w.size();
 if(w[0]!='0'&&w[L-1]!='0'){string u=w;bool exc=one(w);for(int s=0;s<4;s++){string v=w;if(s&1){if(v[0]!='1')continue;v[0]='0';}if(s&2){if(v[L-1]!='1')continue;v[L-1]='0';}if(alt(v))exc=true;}if(exc==m){wa++;printf("ALPHA %s\n",w.c_str());}
  if(w.find('2')==string::npos&&w.find('0')!=string::npos){cat++;if(!m)wa++;}}
 if(N>=25){string u=w.substr(3,L-6);if(!one(u)&&!alt(u)&&!m){wb++;printf("BETA %s\n",w.c_str());}}
 if(m&&N<=22){T t=build(w);int sb=(L-1)&1;for(int P=0;P<t.sz[0];P++)for(int Q=0;Q<t.sz[sb];Q++){if(!sb&&P==Q)continue;pairs++;int e=excluded(t,P,Q);if(e==1){wl++;}}}}
static void dfs(string&w,int left,int z){if(!left){leaf(w);return;}for(int c=0;c<3;c++){if(c==0&&z==2)continue;if(c+1>left)continue;w.push_back('0'+c);dfs(w,left-c-1,c?0:z+1);w.pop_back();}}
int main(int c,char**v){for(N=atoi(v[1]);N<=atoi(v[2]);N++){words=holds=wa=wb=wl=pairs=cat=0;string w;dfs(w,N,0);printf("n=%d words %lld (M) %lld; caterpillars %lld; pairs %lld; wrong: alpha %lld beta %lld lemma3 %lld\n",N,words,holds,cat,pairs,wa,wb,wl);fflush(stdout);}}
