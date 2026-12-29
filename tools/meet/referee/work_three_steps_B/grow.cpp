// Choose a small part of the table: give each listed word a chain (section 5 of the proof file) using as few rows not yet chosen as possible.
// grow big.txt chosen.txt words.txt seed      (chosen.txt is read if present and rewritten)
#include "common.h"
int main(int argc,char**argv){
  vector<string> line; struct En{int q,row,next;}; vector<En> E; struct TN{ array<int,10> ch; int head; }; vector<TN> T;
  auto mk=[&](){TN t; t.ch.fill(0); t.head=-1; T.push_back(t); return (int)T.size()-1;}; mk(); int root[64]; for(int i=0;i<64;i++) root[i]=mk();
  auto ins=[&](int h,const string&w,int q,int row){ int a=root[h]; for(char c:w){int l=lid(c); if(!T[a].ch[l]){int b=mk(); T[a].ch[l]=b;} a=T[a].ch[l];} E.push_back({q,row,T[a].head}); T[a].head=E.size()-1; };
  unordered_map<string,int> key; T.reserve(2700000); E.reserve(9700000);
  { ifstream f(argv[1]); string s; while(getline(f,s)){ istringstream in(s); string tag,w; int p=0,q=0,r=0; in>>tag; if(tag=="B") in>>p>>w>>q; else in>>w>>q>>r; int id=line.size(); line.push_back(s);
      string rv(w.rbegin(),w.rend()); if(tag=="B"){ ins(p,w,q,id); ins(q,rv,p,id);} else { ins(63,w,q,id); ins(q,rv+"e",r,id);} key[s]=id; } }
  mt19937 rng(atoi(argv[4])); uniform_real_distribution<float> U(0,0.3);
  vector<float> cost(line.size()); vector<char> chosen(line.size(),0);
  for(size_t i=0;i<line.size();i++) cost[i]=1+U(rng);
  long n0=0; { ifstream f(argv[2]); string s; while(getline(f,s)){ int r=key.at(s); chosen[r]=1; cost[r]=0; n0++; } }
  key.clear();
  vector<string> ws; { ifstream f(argv[3]); string s; while(f>>s) ws.push_back(s); } shuffle(ws.begin(),ws.end(),rng);
  // rows that many words could use are made cheaper
  vector<unsigned> use(line.size(),0); long fail=0;
  auto solve=[&](const string&w,bool count){
    int L=w.size(); static float D[256][64]; static int bi[256][64],bq[256][64],br[256][64];
    for(int i=0;i<=L;i++) for(int q=0;q<64;q++) D[i][q]=1e9;
    D[0][0]=0; br[0][0]=-1;
    auto run=[&](int h,int i,float base){ int t=root[h]; for(int j=i;j<L;j++){ t=T[t].ch[lid(w[j])]; if(!t) return;
        for(int e=T[t].head;e>=0;e=E[e].next){ float d=base+cost[E[e].row]; int q=E[e].q; if(d<D[j+1][q]){D[j+1][q]=d; bi[j+1][q]=i; bq[j+1][q]=h; br[j+1][q]=E[e].row;} } } };
    for(int i=0;i<L;i++){ for(int q=0;q<63;q++) if(D[i][q]<1e8) run(q,i,D[i][q]); if(i==0) run(63,0,0); }
    int best=-1; for(int q=0;q<63;q++) if(D[L][q]<1e8 && (best<0||D[L][q]<D[L][best])) best=q;
    if(best<0){fail++;return;}
    int i=L,q=best; while(i>0){ int r=br[i][q]; if(count){ if(!chosen[r]) use[r]++; } else if(!chosen[r]){chosen[r]=1;cost[r]=0;} int pi=bi[i][q],pq=bq[i][q]; if(pq==63) break; i=pi; q=pq; }
  };
  for(auto&w:ws) solve(w,true);
  unsigned mx=1; for(auto u:use) mx=max(mx,u);
  for(size_t r=0;r<line.size();r++) if(use[r]&&!chosen[r]) cost[r]-=0.8f*log(1.0+use[r])/log(1.0+mx);
  fail=0; for(auto&w:ws) solve(w,false);
  FILE*f=fopen(argv[2],"w"); long c=0; for(size_t r=0;r<line.size();r++) if(chosen[r]){ fprintf(f,"%s\n",line[r].c_str()); c++; } fclose(f);
  fprintf(stderr,"words %zu, no chain %ld, rows %ld -> %ld\n",ws.size(),fail,n0,c);
}
