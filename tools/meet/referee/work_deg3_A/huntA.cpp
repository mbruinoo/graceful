// lists words (regular runs between awkward ends, or random) of lo..hi nodes with pairs of the statement; second column of the list says what the parity rule says
// huntA seed words lo hi kind per > list ; lines "w p q", and on stderr "w p q excluded|allowed"
#include "ra.h"
int main(int c,char**v){mt19937 rg(atoi(v[1]));int N=atoi(v[2]),lo=atoi(v[3]),hi=atoi(v[4]),kind=atoi(v[5]),per=atoi(v[6]);static const char*U[]={"1","3","20","31","001","003","002","1002","30","10","2","31300","0013","3001","2003","3131","1310","33310"};set<string>seen;
 for(int t=0;t<N;t++){W w;int tgt=lo+rg()%(hi-lo+1);auto add=[&](const string&s){for(char ch:s){int l=ch-'0';if(!l&&w.size()>1&&!w.back()&&!w[w.size()-2])l=1+rg()%3;w.push_back(l);}};auto rl=[&](int k){while(k--)add(string(1,char('0'+rg()%4)));};
  if(kind==0)rl(200);else{rl(rg()%4);string u=U[rg()%18];int m=rg()%3,z=rg()%2;for(int i=0;i<60;i++)add(m==0?(rg()%2?"1":"3"):m==1?(z^=1,z?"2":"0"):u);}
  while(nodes(w)>tgt)w.pop_back();if(kind)for(int i=0;i<(int)(rg()%4);i++)w[w.size()-1-i]=rg()%4;bool b=0;for(size_t i=0;i+2<w.size();i++)if(!w[i]&&!w[i+1]&&!w[i+2])b=1;if(b||nodes(w)<22||!seen.insert(W2S(w)).second)continue;
  G g;auto f=g.strand(w,0);int B=g.cnt[g.side[f.second]];vector<pair<int,int>>P;for(int p=0;p<5;p++)for(int q=0;q<B;q++)if(inD(p,q,w.size()&1))P.push_back({p,q});if(getenv("MID")){P.clear();int A=g.cnt[0];for(int p=5;p<A-5;p++)for(int q=5;q<B-5;q++)if(!(w.size()%2&&p==q))P.push_back({p,q});}shuffle(P.begin(),P.end(),rg);if((int)P.size()>per)P.resize(per);
  for(auto&a:P){printf("%s %d %d\n",W2S(w).c_str(),a.first,a.second);fprintf(stderr,"%s %d %d %s\n",W2S(w).c_str(),a.first,a.second,exclG(w,a.first,a.second)?"excluded":"allowed");}}}
