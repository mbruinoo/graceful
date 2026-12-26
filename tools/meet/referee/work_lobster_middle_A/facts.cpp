#include "small.h"
// tests of small.h: 259 words of 19..46 nodes with an excluded pair of T; no excluded pair is met (sample); longest parity-type words without regular stretch
int main(){REGL()=99;vector<vector<string>>W(26);W[0]={""};
  for(int n=1;n<=25;n++)for(int l=0;l<3;l++)if(n-l-1>=0)for(auto&w:W[n-l-1])if(legalTail(w+char('0'+l)))W[n].push_back(w+char('0'+l));
  auto hasx=[](const string&w,int*pp=0,int*qq=0){if(!mayexcl(w))return false;int z[2];sides(w,0,z);int e=(w.size()+1)%2;for(int P=0;P<z[0];P++)for(int Q=0;Q<z[e];Q++)if(Tpair(P,Q,z[0],z[e],e==0)&&excluded(w,0,P,Q)){if(pp)*pp=P,*qq=Q;return true;}return false;};
  int tot=0;map<int,int>by;int reg6=0,mx=0;for(int n=19;n<=24;n++)for(auto&w:W[n])if(hasx(w)){tot++;by[n]++;REGL()=6;if(legal(w))reg6++,mx=max(mx,n);REGL()=99;}
  set<string>ends;for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)ends.insert({char('0'+a),char('0'+b),char('0'+c)});
  set<string>c;for(auto&a:ends)for(auto&e:ends)for(int ty=0;ty<3;ty++)for(int L=1;L<=40;L++){string r;for(int i=0;i<L;i++)r+=ty==0?'1':(i+ty)%2?'2':'0';string w=a+r+e;int n=cntn(w);if(n>=25&&n<=46&&legal(w))c.insert(w);}
  for(auto&w:c)if(hasx(w)){tot++;by[cntn(w)]++;REGL()=6;if(legal(w))reg6++,mx=max(mx,cntn(w));REGL()=99;}
  printf("words with an excluded pair of T, 19..46 nodes: %d (text: 259); without a regular stretch of 6: %d, largest %d nodes\n",tot,reg6,mx);
  long ch=0,bad=0;for(int n=8;n<=11;n++)for(auto&w:W[n]){int z[2];sides(w,0,z);int e=(w.size()+1)%2;for(int P=0;P<z[0];P++)for(int Q=0;Q<z[e];Q++)if(excluded(w,0,P,Q)){Ex x;ch++;if(x.run(w,0,P,Q)==1)bad++;}}
  printf("excluded pairs at 8..11 nodes: %ld, met: %ld\n",ch,bad);
  long ask=0,no=0;Ex x;clock_t t0=clock();for(size_t i=0;i<W[19].size();i+=1500){auto&w=W[19][i];int z[2];sides(w,0,z);int e=(w.size()+1)%2;for(int P=0;P<z[0];P++)for(int Q=0;Q<z[e];Q++)if(Tpair(P,Q,z[0],z[e],e==0)&&!excluded(w,0,P,Q)){ask++;if(x.run(w,0,P,Q)!=1)no++;}}
  printf("19 nodes, sample: %ld pairs of T not excluded, not met %ld; %.1f s\n",ask,no,(clock()-t0)/1e6);
  int m7=99,m6=99;for(int n=19;n<=25;n++)for(auto&w:W[n]){int z[2];sides(w,0,z);m7=min(m7,z[0]);m6=min(m6,z[1]);}printf("smallest side with first spine node %d, any side %d\n",m7,m6);
}
