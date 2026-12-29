// own reader, row check, walk over all words, and whole-tree builder
#include "common.h"
struct Row{char kind;int p,q,r;string w;vector<int>f;};
struct Block{string w;int p,q;vector<vector<int>>lab;};   // p=-1: cap block; lab per letter (cap: capn)
struct Bk{string w;int p,q;int capn;vector<vector<int>>lab;};
int main(int argc,char**argv){
  bool NOPAR=getenv("NOPAR"); string letters=getenv("LET")?getenv("LET"):L;
  int whole=argc>2?atoi(argv[2]):0;
  ifstream in(argv[1]);string line;vector<Row>rows;int bad=0;
  while(getline(in,line)){istringstream s(line);Row r;s>>r.kind;if(r.kind=='B')s>>r.p>>r.w>>r.q;else{assert(r.kind=='T');s>>r.w>>r.q>>r.r;}
    int x;while(s>>x)r.f.push_back(x);
    Tree t=build(r.w,r.kind=='T');bool ok=r.w.size()&&issum(t,r.f);
    if(ok){auto c=colours(t);int sz[2]={0,0};for(int y:c)sz[y]++;int last=t.spine.back();
      if(r.f[last]!=sz[c[last]]-1-r.q)ok=0; if(r.kind=='B'&&r.f[t.spine[0]]!=r.p)ok=0; if(r.kind=='T'&&r.f[0]!=r.r)ok=0;}
    if(!ok){bad++;continue;}rows.push_back(r);}
  printf("rows %zu good, %d wrong\n",rows.size(),bad); if(bad)return 1;
  vector<Bk>blocks;
  for(auto&r:rows){Tree t=build(r.w,r.kind=='T');auto c=colours(t);int sz[2]={0,0};for(int y:c)sz[y]++;
    int off=r.kind=='T';vector<vector<int>>lab;for(size_t i=0;i<r.w.size();i++){int a=t.start[i],b=a+lsize(lid(r.w[i]));lab.emplace_back(r.f.begin()+a,r.f.begin()+b);}
    vector<vector<int>>tl;for(size_t i=0;i<r.w.size();i++){tl.push_back({});for(int k=t.start[i];k<t.start[i]+lsize(lid(r.w[i]));k++)tl.back().push_back(sz[c[k]]-1-r.f[k]);}
    reverse(tl.begin(),tl.end());string rw(r.w.rbegin(),r.w.rend());
    if(!off){blocks.push_back({r.w,r.p,r.q,-1,lab});blocks.push_back({rw,r.q,r.p,-1,tl});}
    else{blocks.push_back({r.w,-1,r.q,r.f[0],lab}); tl.push_back({sz[c[0]]-1-r.f[0]});blocks.push_back({rw+"e",r.q,r.r,-1,tl});}}
  // every block, turned ones included, re-tested from the definition
  for(auto&b:blocks){Tree t=build(b.w,b.p<0);vector<int>f;if(b.p<0)f.push_back(b.capn);for(auto&v:b.lab)f.insert(f.end(),v.begin(),v.end());
    auto c=colours(t);int sz[2]={0,0};for(int y:c)sz[y]++;int last=t.spine.back();
    assert(issum(t,f));assert(f[last]==sz[c[last]]-1-b.q);if(b.p>=0)assert(f[t.spine[0]]==b.p);}
  // trie: one root per entry
  struct N{int ch[11];uint64_t ex=0;int blk[1]={-1};N(){memset(ch,-1,sizeof ch);}};
  vector<N>T;map<int,int>root;map<pair<int,int>,int>bid; // (node,q)->block
  for(size_t i=0;i<blocks.size();i++){auto&b=blocks[i];if(!root.count(b.p)){root[b.p]=T.size();T.emplace_back();}int x=root[b.p];
    for(char ch:b.w){int l=lid(ch);if(T[x].ch[l]<0){T[x].ch[l]=T.size();T.emplace_back();}x=T[x].ch[l];}
    assert(b.q<64&&b.q>=0);T[x].ex|=1ull<<b.q;bid.emplace(make_pair(x,b.q),i);}
  // merge trie nodes with the same future
  vector<int>cls(T.size(),-1);map<array<long long,12>,int>ids;vector<array<long long,12>>C;
  for(int x=(int)T.size()-1;x>=0;x--){array<long long,12>k;k[0]=T[x].ex;for(int l=0;l<11;l++)k[l+1]=T[x].ch[l]<0?-1:cls[T[x].ch[l]];
    auto it=ids.find(k);if(it==ids.end()){it=ids.emplace(k,C.size()).first;C.push_back(k);}cls[x]=it->second;}
  int nc=C.size();auto ext=[&](int c){for(int l=1;l<=11;l++)if(C[c][l]>=0)return true;return false;};
  printf("trie %zu nodes, %d classes\n",T.size(),nc);
  // elements: 0..63 done q; 64+c open class (cap root included)
  auto step=[&](const vector<int>&S,int l,vector<int>&out){out.clear();uint64_t done=0;
    for(int e:S){int c;if(e<64){if(!root.count(e))continue;c=cls[root[e]];}else c=e-64;
      long long d=C[c][l+1];if(d<0)continue;done|=(uint64_t)C[d][0];if(ext(d))out.push_back(64+d);}
    for(int q=0;q<64;q++)if(done>>q&1)out.push_back(q);sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());};
  struct St{vector<int>S;int k,n;string w;};
  // parity: 0 A-even 1 A-odd 2 B-even 3 B-odd 4 never
  auto kap=[&](int k,int l){if(k==4)return 4;if(k<2)return l==0?k+2:4;return l==lid('b')?1-(k-2):4;};
  vector<St>Q;vector<vector<int>>byelem(64+nc);vector<int>empt;long kept=0,refused=0,dropped=0,emptykept=0;
  vector<St>K;
  auto covered=[&](const St&s){auto cov=[&](int i){const St&a=K[i];return a.n>=s.n&&(a.k==s.k||a.k==4)&&includes(s.S.begin(),s.S.end(),a.S.begin(),a.S.end());};
    for(int i:empt)if(cov(i))return true;for(int e:s.S)for(int i:byelem[e])if(cov(i))return true;return false;};
  auto cmp=[](const pair<size_t,size_t>&a,const pair<size_t,size_t>&b){return a>b;};
  priority_queue<pair<size_t,size_t>,vector<pair<size_t,size_t>>,decltype(cmp)>pq(cmp);
  auto push=[&](St&&s){pq.push({s.S.size(),Q.size()});Q.push_back(move(s));};
  {St s;s.S={0};if(root.count(-1))s.S.push_back(64+cls[root[-1]]);sort(s.S.begin(),s.S.end());s.k=0;s.n=1;push(move(s));}
  vector<size_t>freq(64+nc,0);vector<int>o,oe;vector<string>ref;
  while(pq.size()){auto[sz,i]=pq.top();pq.pop();St s=move(Q[i]);
    if(covered(s)){dropped++;continue;}
    int id=K.size();K.push_back(s);
    if(s.S.empty()){empt.push_back(id);emptykept++;}else{int best=s.S[0];for(int e:s.S)if(byelem[e].size()<byelem[best].size())best=e;byelem[best].push_back(id);}
    step(s.S,0,oe);bool good=(oe.size()&&oe[0]<64)||s.n<=21||(!NOPAR&&s.k==3);
    if(!good){refused++;if(ref.size()<20)ref.push_back(s.w+"e");}
    for(char ch:letters){int l=lid(ch);St t;step(s.S,l,t.S);t.k=kap(s.k,l);t.n=min(22,s.n+lsize(l));t.w=s.w+ch;if(!covered(t))push(move(t));}
    if(K.size()%200000==0)fprintf(stderr,"kept %zu queue %zu\n",K.size(),pq.size());
    if(NOPAR&&refused>=20)break;}
  printf("kept %zu states (%ld with empty set), dropped %ld, refused %ld\n",K.size(),emptykept,dropped,refused);
  sort(ref.begin(),ref.end(),[](const string&a,const string&b){return a.size()<b.size();});for(auto&w:ref)printf("  refused %s\n",w.c_str());
  if(!whole)return refused?2:0;
  // whole trees
  mt19937 rng(20261229);int built=0,wrong=0,miss=0,par=0,mink=1e9,maxk=0;long nodes_lo=1e9,nodes_hi=0,joins=0,turnedT=0,kletters=0,allletters=0;
  for(int it=0;it<whole;it++){int target=it<10?23+it:(it<20?1000-(it-10):23+rng()%978);
    int kw=it%4; // weight of k
    string v;int n=1;
    while(n+1<target){int l;unsigned r=rng()%100;int pk=kw==0?9:kw==1?50:kw==2?80:97;l=(int)(r)<pk?lid('k'):rng()%11;
      if(n+1+lsize(l)>1002)l=0;v+=L[l];n+=lsize(l);}
    string w=v+"e";int m=w.size();
    vector<uint64_t>D(m+1,0);vector<vector<pair<int,int>>>back(m+1,vector<pair<int,int>>(64,{-2,-1}));D[0]=1;
    auto run=[&](int i,int entry){if(!root.count(entry))return;int x=root[entry];for(int j=i;j<m;j++){x=T[x].ch[lid(w[j])];if(x<0)return;
      for(int q=0;q<64;q++)if((T[x].ex>>q&1)&&!(D[j+1]>>q&1)){D[j+1]|=1ull<<q;back[j+1][q]={(entry<0?-1:i),bid[{x,q}]};}}};
    run(0,-1);for(int i=0;i<m;i++)for(int p=0;p<64;p++)if(D[i]>>p&1)run(i,p);
    if(!D[m]){ if(!NOPAR){miss++;} continue;}
    int q=__builtin_ctzll(D[m]),pos=m;vector<int>chain;bool capblk=false;
    while(pos>0){auto[i,b]=back[pos][q];assert(b>=0);chain.push_back(b);if(i<0){capblk=true;pos=0;}else{pos=i;q=blocks[b].p;}}
    if(!capblk)assert(q==0);
    reverse(chain.begin(),chain.end());
    // assemble by the ring join
    Tree t;t.add();vector<int>f={0};vector<int>col={0};int nE[2]={1,0};int last=0;size_t ci=0;
    if(capblk){f[0]=blocks[chain[0]].capn;}
    for(;ci<chain.size();ci++){Bk&b=blocks[chain[ci]];bool isc=b.p<0;
      Tree bt=build(b.w,isc);auto bc=colours(bt);vector<int>bf;if(isc)bf.push_back(b.capn);for(auto&z:b.lab)bf.insert(bf.end(),z.begin(),z.end());
      int bs[2]={0,0};for(int y:bc)bs[y]++;
      if(isc){assert(ci==0);t=bt;f=bf;col=bc;nE[0]=bs[0];nE[1]=bs[1];last=bt.spine.back();continue;}
      int Ec=col[last],Fc=1-Ec,first=bt.spine[0];int addF=nE[Fc],addE=nE[Ec];int base=t.n;
      for(int k=0;k<bt.n;k++){bool same=bc[k]==bc[first];col.push_back(same?Fc:Ec);f.push_back(bf[k]+(same?addF:addE));}
      t.n+=bt.n;for(auto&e:bt.E)t.E.push_back({e.first+base,e.second+base});t.E.push_back({last,base+first});
      for(int y:bc)nE[y==bc[first]?Fc:Ec]++;last=base+bt.spine.back();joins++;}
    Tree ref2=build(w,true);
    auto es=[](Tree&a){vector<pair<int,int>>e=a.E;for(auto&x:e)if(x.first>x.second)swap(x.first,x.second);sort(e.begin(),e.end());return e;};
    bool ok=ref2.n==t.n&&es(ref2)==es(t)&&issum(t,f);
    if(ok){auto c=colours(t);int kk=0;for(int y:c)kk+=y==0;vector<int>g(t.n);for(int i=0;i<t.n;i++)g[i]=c[i]==0?kk-1-f[i]:f[i]+kk;ok=isalpha(t,g);}
    if(!ok)wrong++;built++;nodes_lo=min(nodes_lo,(long)t.n);nodes_hi=max(nodes_hi,(long)t.n);
    int nk=count(w.begin(),w.end(),'k');kletters+=nk;allletters+=m;}
  printf("whole: %d built, %d wrong, %d not spelled, nodes %ld..%ld, k share %.2f, %ld ring joins\n",built,wrong,miss,nodes_lo,nodes_hi,(double)kletters/allletters,joins);
  return refused||wrong||miss?2:0;}
