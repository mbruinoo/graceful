// Referee B: base case, own code, plain recursion on suffixes. good(w) = slots of x reached by: exact table (<=12 nodes), slot 0, inside out,
// and one chip (chain of rings, x slot<4) turned or not, the rest being a shorter word. mode b: beta<=lim. mode m: phi/2 + (beta nodes after that many F nodes) <= lim.
#include "lines.h"
const int E=12;map<string,Tab>X;int lim;char mode;
struct Cx{vector<U>G;vector<int>B,P;long n=0;vector<string>miss;};
bool in(const string&w,bool F){int b=0,p=0;bool f=F;for(char c:w){if(f)p++,b+=c-'0';else b++;f=!f;}if(mode=='b')return b<=lim;
 int T=p/2,q=0,r=0;f=F;for(char c:w){if(f){if(q>=T)r+=c-'0';q++;}else if(q>=T)r++;f=!f;}if(T==0)r=b;return T+r<=lim;}
void add(const string&w,bool F,Cx&x,bool count){int k=w.size();int b=x.B.back(),p=x.P.back();if(F)p++,b+=w[0]-'0';else b++;int l=F?p:b;U g=1;int n=b+p;
 auto it=n<=E?X.find(w):X.end(); if(n<=E){g=0;for(int t=0;t<l;t++)if(it->second[t])g|=1ull<<t;}
 else{vector<array<unsigned char,4>>D(k,array<unsigned char,4>{});D[0]={1,2,4,8};int cb=0,cp=0;bool f=F;
  for(int c=1;c<k;c++){if(f)cp++,cb+=w[c-1]-'0';else cb++;f=!f;int m=0;for(int i=c-1;i>=0;i--){m+=1+w[i]-'0';if(m>E)break;auto&t=X.find(w.substr(i,c-i))->second;for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(D[i][z]>>e&1)D[c][z]|=t[e]&255;}
   int lx=F?cp:cb,cy=f?cb:cp;/*last node: B if next is F*/ U gr=x.G[k-c];for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(D[c][z]>>e&1){if(z<lx&&e<cy&&(gr>>(cy-1-e)&1))g|=1ull<<(lx-1-z);if(gr>>e&1)g|=1ull<<z;}}
  for(int t=0;t<l;t++)if(g>>t&1)g|=1ull<<(l-1-t);}
 x.G.push_back(g);x.B.push_back(b);x.P.push_back(p);
 if(count){x.n++;for(int t=0;t<l;t++)if(!(g>>t&1)&&2*t!=l-1)x.miss.push_back(w+" "+to_string(t)+" n="+to_string(n)+" beta="+to_string(b));}}
void rec(string&w,bool F,Cx&x){for(int a=0;a<=(F?2:0);a++){string z=char('0'+a)+w;if(!in(z,F))continue;add(z,F,x,true);rec(z,!F,x);x.G.pop_back();x.B.pop_back();x.P.pop_back();}}
int main(int c,char**v){mode=v[1][0];lim=atoi(v[2]);vector<string>all;words(E,2,all);vector<Tab>T(all.size());
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<all.size();i++)T[i]=Lines(all[i]).T;
 for(size_t i=0;i<all.size();i++)X[all[i]]=T[i];
 // tasks: suffixes of 7 letters; shorter ones counted separately. all-0 words of one length: both types occur, F and B
 vector<pair<string,bool>>task;Cx tot;function<void(string,bool,Cx&)>pre=[&](string w,bool F,Cx&x){for(int a=0;a<=(F?2:0);a++){string z=char('0'+a)+w;if(!in(z,F))continue;add(z,F,x,true);if(z.size()==7)task.push_back({z,F});else pre(z,!F,x);x.G.pop_back();x.B.pop_back();x.P.pop_back();}};
 for(int F=0;F<2;F++){tot.G={0};tot.B={0};tot.P={0};pre("",F,tot);}
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<task.size();i++){Cx x;x.G={0};x.B={0};x.P={0};string w=task[i].first;bool F=task[i].second;for(int d=6;d>=0;d--)add(w.substr(d),(d%2==0)==F,x,false);rec(w,!F,x);
#pragma omp critical
  {tot.n+=x.n;for(auto&s:x.miss)tot.miss.push_back(s);}}
 sort(tot.miss.begin(),tot.miss.end());tot.miss.erase(unique(tot.miss.begin(),tot.miss.end()),tot.miss.end());printf("mode %c lim %d: %ld words, slots off the middle not reached: %zu\n",mode,lim,tot.n,tot.miss.size());for(auto&s:tot.miss)puts(("  "+s).c_str());}
