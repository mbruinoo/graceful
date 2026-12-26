// Lemma 4 of new_trees_B_26dec.md against the definition of "excluded", every word of n nodes.
// Usage: lemma4 nmin nmax [full]    full = no pruning (cross-check of the pruning)
// Pruning: once some side has a two-node AND an odd-degree node that can never be known (leaf or leg node, or
// spine node with at least 3 letters after it), no completion has a known sum on that side: nothing is excluded,
// so every place is served; such completions are only counted, and it is checked that they are not table words
// by comparing the number of table words met at the leaves with the number written down directly.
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
static bool isAlt(const string&m){for(size_t i=0;i<m.size();i++)if(m[i]!=(i%2?'0':'2'))return false;return !m.empty()&&m.back()=='2';}
// row of the table: 0 none, 1.. as printed
static int row(const string&w){int L=w.size();if(w[0]=='0'){bool ok=true;for(int i=1;i<L;i++)if(w[i]!='1')ok=false;if(ok)return 1;}
 string r;if(w[0]=='1')r=w.substr(1);else if(w[0]=='0'&&w[1]=='0')r=w.substr(2);else return 0;
 if(isAlt(r))return 2;const char*e[]={"0","1","00","10","100"};int id[]={3,4,4,5,6};
 for(int i=0;i<5;i++){int m=strlen(e[i]);if((int)r.size()>m&&r.substr(r.size()-m)==e[i]&&isAlt(r.substr(0,r.size()-m)))return id[i];}return 0;}
static bool promised(int r,int n,int q,int G){int m=n%8;bool ext=q==0||q==G-1;switch(r){case 0:return true;case 1:return q%2==0;case 2:return (m==1)==(q%2==0);case 3:return (m==2)==(q%2==0);case 4:return m==3;case 5:return m==4||!ext;case 6:return m==5||!ext;}return false;}
ll words,leaves,pruned,tab,places,wrong,conf;int N;bool full;ll cnt[64][3];
static void leaf(const string&w){leaves++;T t=build(w);int L=w.size(),sb=(L-1)&1,G=t.sz[sb],A=t.sz[0];int r=row(w);if(r)tab++;
 if(A<7||G<7){printf("SMALL SIDE %s\n",w.c_str());wrong++;}
 for(int q=0;q<G;q++){places++;bool ok=false;for(int p=1;p<=4;p++){int P=q?p:A-1-p,Q=q;if(sb==0&&P==Q)continue;int e=excluded(t,P,Q);if(e<0)conf++;if(e==0)ok=true;}
  // impossibility where not promised: excluded for EVERY place of a, not only the four
  if(!ok)for(int P=0;P<A;P++)if(!(sb==0&&P==q)&&excluded(t,P,q)==0)printf("NOTE %s q=%d open at P=%d\n",w.c_str(),q,P);
  if(ok!=promised(r,t.n,q,G)){wrong++;if(wrong<20)printf("WRONG %s row %d q=%d ok=%d\n",w.c_str(),r,q,ok);}}}
static ll compl_(int rest,int z){return cnt[rest][z];}
static void dfs(string&w,int left,int z){if(!left){words++;leaf(w);return;}
 if(!full&&w.size()>=4){bool k[2][2]={{0,0},{0,0}};int l=w.size();for(int i=0;i<l;i++){int s=i&1;if(w[i]=='1')k[s^1][1]=1;if(w[i]=='2'){k[s^1][0]=1;k[s][1]=1;}if(i>0&&i<=l-3)k[s][w[i]!='0']=1;}
  if((k[0][0]&&k[0][1])||(k[1][0]&&k[1][1])){ll c=compl_(left,z);words+=c;pruned+=c;return;}}
 for(int c=0;c<3;c++){if(c==0&&z==2)continue;if(c+1>left)continue;w.push_back('0'+c);dfs(w,left-c-1,c?0:z+1);w.pop_back();}}
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);full=c>3;for(int z=0;z<3;z++)cnt[0][z]=1;for(int r=1;r<64;r++)for(int z=0;z<3;z++){cnt[r][z]=(z<2?cnt[r-1][z+1]:0)+(r>=2?cnt[r-2][0]:0)+(r>=3?cnt[r-3][0]:0);}
 for(N=a;N<=b;N++){words=leaves=pruned=tab=places=wrong=conf=0;string w;dfs(w,N,0);
  // table words written down directly
  set<string>S;{string o="0";while((int)o.size()*2-1<N)o+='1';if((int)o.size()*2-1==N)S.insert(o);for(string f:{"1","00"})for(string e:{"","0","1","00","10","100"}){string m="2";for(int k=0;k<20;k++){string x=f+m+e;int n=0;for(char ch:x)n+=ch-'0'+1;if(n==N)S.insert(x);m+="02";}}}
  printf("n=%d words %lld (total %lld) looked at %lld pruned %lld table words %lld (direct %zu) places %lld conflicts %lld wrong %lld\n",N,words,cnt[N][0],leaves,pruned,tab,S.size(),places,conf,wrong);fflush(stdout);
  if(words!=cnt[N][0]||tab!=(ll)S.size())puts("MISMATCH");}}
