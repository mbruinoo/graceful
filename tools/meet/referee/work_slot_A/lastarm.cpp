// lastarm N: arms of 11..N nodes whose FIRST node has leaves (type F).  For which d (places behind x1 in a block of m = o+c) with o <= d <= c-1
// is there NO graceful line of the arm at all (throat or not) with x1 on label d?   (Such d are not reached by a throat line or its mirror.)
#include "ref.h"
unordered_map<string,Ring> RT;int RE;
struct G{int n;vector<int>par,nx;vector<int>pos;U us,oc;long cnt;bool go(int u){if(u==n)return true;cnt++;int p=par[u];for(int i=nx[u]?pos[u-1]+1:0;i<n;i++)if(!(oc>>i&1)){int d=abs(i-pos[p]);if(us>>d&1)continue;us|=1ull<<d;oc|=1ull<<i;pos[u]=i;if(go(u+1))return true;us&=~(1ull<<d);oc&=~(1ull<<i);}return false;}
 bool run(const string&w,int d){n=0;par.clear();nx.clear();int pr=-1;for(char c:w){int me=n++;par.push_back(pr);nx.push_back(0);for(int k=0;k<c-'0';k++){par.push_back(me);nx.push_back(k>0);n++;}pr=me;}pos.assign(n,0);pos[0]=d;us=1;oc=1ull<<d;cnt=0;return go(1);}};
int main(int c,char**v){int N=atoi(v[1]);long gap=0,none=0;vector<pair<int,string>>r;words(N,2,[&](const string&w,int F){int n=nn(w);if(!F||n<11)return;int o=0;for(size_t i=0;i<w.size();i++)o+=i%2?w[i]-'0':1;int f=(w.size()+1)/2;o=f;for(size_t i=1;i<w.size();i+=2)o+=w[i]-'0';int cc=n-o;for(int d=o;d<cc;d++){gap++;G g;if(!g.run(w,d)){none++;r.push_back({n,w+" m="+to_string(n)+" o="+to_string(o)+" c="+to_string(cc)+" d="+to_string(d)});}}});
 printf("positions with o<=d<=c-1: %ld, truly impossible: %ld\n",gap,none);sort(r.begin(),r.end());for(size_t i=0;i<r.size()&&i<12;i++)puts(r[i].second.c_str());}
