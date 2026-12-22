// last arm, first node x of type F: is there a graceful line (throat NOT required) of the word with x on position p? all words F-start, 11<=n<=N, every p.
#include "lines.h"
struct G{string w;int k,n,p;vector<int>par,lf,at;bool ok=false;long cnt=0;vector<vector<int>>ad;vector<int>pos;
 bool put(int u,int s,U&L){U l=L;for(int v:ad[u])if(pos[v]>=0){int d=abs(pos[v]-s);if(l>>d&1)return false;l|=1ull<<d;}L=l;pos[u]=s;at[s]=u;return true;}
 void un(int u){at[pos[u]]=-1;pos[u]=-1;}
 void rec(int len,U L){if(ok)return;while(len&&(L>>len&1))len--;if(!len){ok=true;return;}
  for(int a=0;a+len<n;a++){int b=a+len,u=at[a],v=at[b];if(u>=0&&v>=0)continue;
   if(u>=0||v>=0){int r=u>=0?u:v,s=u>=0?b:a;bool l1=false;for(int z:ad[r])if(pos[z]<0){if(z!=0&&ad[z].size()==1){if(l1)continue;l1=true;}if((z==0)!=(s==p))continue;U M=L;if(put(z,s,M)){rec(len-1,M);un(z);}if(ok)return;}}
   else for(int z=0;z<n;z++)if(pos[z]<0)for(int y:ad[z])if(pos[y]<0){if((z==0)!=(a==p)||(y==0)!=(b==p))continue;U M=L;if(put(z,a,M)){U K=M;if(put(y,b,K)){rec(len-1,K);un(y);}un(z);}if(ok)return;}}}
 G(string w_,int p_):w(w_),p(p_){k=w.size();n=nn(w);ad.resize(n);int o=0,pr=-1;for(char c:w){if(pr>=0)ad[pr].push_back(o),ad[o].push_back(pr);for(int t=0;t<c-'0';t++)ad[o].push_back(o+1+t),ad[o+1+t].push_back(o);pr=o;o+=1+c-'0';}pos.assign(n,-1);at.assign(n,-1);rec(n-1,1);}};
int main(int c,char**v){int N=atoi(v[1]);vector<string>a;words(N,2,a);long q=0,gapn=0;vector<string>out;
#pragma omp parallel for schedule(dynamic,1) reduction(+:q,gapn)
 for(size_t i=0;i<a.size();i++){auto&w=a[i];if(nn(w)<11||w[0]=='0'&&w.find_first_not_of('0')!=string::npos&&w.find_first_not_of('0')%2==1)continue;
  int o=0,cc=0;for(size_t j=0;j<w.size();j++){(j%2?cc:o)++;if(j%2==0)cc+=w[j]-'0';}int n=o+cc;
  for(int d=o;d<cc;d++){int p=n-1-d;q++;gapn++;G g(w,p);if(!g.ok)
#pragma omp critical
   out.push_back(w+" n="+to_string(n)+" o="+to_string(o)+" c="+to_string(cc)+" d="+to_string(d));}}
 printf("F-start words, 11<=n<=%d: pairs (word,d) with o<=d<=c-1 not served by a throat line: %ld; no graceful line at all: %zu\n",N,gapn,out.size());sort(out.begin(),out.end());for(size_t i=0;i<out.size()&&i<15;i++)puts(out[i].c_str());}
