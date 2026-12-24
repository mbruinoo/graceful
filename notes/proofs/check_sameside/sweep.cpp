// Usable cuts (Lemma 1) into good pieces, for every word and every node of trees with n nodes.
//   sweep n goodfile     goodfile: lines "word node" = pieces of 20 to 30 nodes with Jp (from check.cpp); 31 nodes and more count as good
// "Node" = step i or L+i for the leaf at step i, steps from 0. Words 0..L-1 in bits. One word of each mirror pair.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; typedef unsigned __int128 B;
static unordered_set<string> G; static int J=5;
struct X{int L;char w[100];int pre[2][101];int n; // pre[side][i] = nodes on that side in letters 0..i-1
  int z[101]; // z[i] = number of 0 letters among 0..i-1
  void fin(){pre[0][0]=pre[1][0]=z[0]=0;for(int i=0;i<L;i++){pre[i&1][i+1]=pre[i&1][i]+1;pre[1-(i&1)][i+1]=pre[1-(i&1)][i]+w[i];z[i+1]=z[i]+!w[i];}n=pre[0][L]+pre[1][L];}
  int nodes(int a,int b)const{return pre[0][b]-pre[0][a]+pre[1][b]-pre[1][a];}
  int in0(int a,int b)const{return b-a<=2?0:z[b-1]-z[a+1];} }; // 0s strictly inside letters a..b-1
static bool good(const X&x,int a,int b,int v){int m=x.nodes(a,b);if(m>=31)return true;if(m<20)return false;
  string s;for(int i=a;i<b;i++)s+=char('0'+x.w[i]);int k=b-a;int u=v<x.L?v-a:k+(v-x.L-a);return G.count(s+" "+to_string(u));}
static bool sides(const X&x,int a,int b){return x.pre[0][b]-x.pre[0][a]>=7&&x.pre[1][b]-x.pre[1][a]>=7;}
static bool cutok(const X&x,int v,int c){int L=x.L,i=v<L?v:v-L;if(i<c+1)return false;int R=v<L?(i&1):1-(i&1),P=(c-1)&1,Q=1-P;
  int Rx=x.pre[R][c],Ry=x.pre[R][L]-Rx,Px=x.pre[P][c],Qy=x.pre[Q][L]-x.pre[Q][c];
  if(Rx>Ry||Qy-Px>J)return false; int ix=x.in0(0,c),iy=x.in0(c,L);
  if(!x.w[c-1]&&!ix&&x.w[0])return false;
  bool v0=v<L&&!x.w[v]&&v<L-1; 
  if(!x.w[c]&&!(iy-(v0?1:0)>0||(!x.w[L-1]&&!v0)))return false;
  if(v>=L&&iy<=1){ // tight?
    bool nr=i==c+1&&iy==1&&!x.w[c+2]&&c+2<L-1;
    bool fr=(i==L-1&&(iy==0||(!x.w[L-2]&&L-2>c)))||(i==L-2&&iy==1&&!x.w[L-3]&&L-3>c);
    if(nr||fr){if(!x.w[c])return false;if(!ix&&!(fr&&Ry>=Rx+2))return false;}}
  return true;}
static bool some(const X&x,int v){for(int c=2;c<x.L-2;c++){if(x.nodes(0,c)<20||x.nodes(c,x.L)<20)continue;if(sides(x,0,c)&&sides(x,c,x.L)&&cutok(x,v,c)&&good(x,0,c,c-1)&&good(x,c,x.L,v))return true;}return false;}
// least step from which every node on side R is served by one simple cut (u leafed, x has an interior 0, both pieces >= 31)
static void simple(const X&x,int from[2]){int L=x.L;for(int R=0;R<2;R++){from[R]=L+5;for(int c=3;c<L-2;c++){if(x.nodes(0,c)<31)continue;if(x.nodes(c,L)<31)break;if(!x.w[c]||!x.in0(0,c))continue;
      int P=(c-1)&1,Rx=x.pre[R][c],Ry=x.pre[R][L]-Rx;if(Rx>Ry)break;if(x.pre[1-P][L]-x.pre[1-P][c]-x.pre[P][c]>J)continue;from[R]=c+1;break;}}}
static X mirror(const X&x){X y;y.L=x.L;for(int i=0;i<x.L;i++)y.w[i]=x.w[x.L-1-i];y.fin();return y;}
int main(int ac,char**av){int n=atoi(av[1]);if(ac>2){ifstream f(av[2]);string a,b;while(f>>a>>b)G.insert(a+" "+b);}
  // prefixes to about 26 nodes, then in parallel
  vector<pair<string,int>> st;function<void(string&,int,int,int)> rec;long words=0,pairs=0,none=0;double t0=omp_get_wtime();vector<string> ex;
  struct R1{int n;long&words,&pairs,&none;vector<string>&ex;X x;
    void leaf(int ep){x.fin();if(ep==1&&!x.in0(0,x.L))return;X y=mirror(x);int c=memcmp(y.w,x.w,x.L);if(c<0)return;words++;int f1[2],f2[2];simple(x,f1);simple(y,f2);int L=x.L;
      for(int i=0;i<L;i++)for(int lf=0;lf<=x.w[i];lf++){pairs++;int s=lf?1-(i&1):(i&1);if(i>=f1[s])continue;int i2=L-1-i;int s2=lf?1-(i2&1):(i2&1);if(i2>=f2[s2])continue;
        if(some(x,lf?L+i:i)||some(y,lf?L+i2:i2))continue;none++;if(ex.size()<3){string q;for(int j=0;j<L;j++)q+=char('0'+x.w[j]);ex.push_back(q+" "+to_string(lf?L+i:i));}}}
    void go(int m,int ep){ if(m==n&&x.L>=2)leaf(ep);if(m>=n)return;int L=x.L;bool z=L>0&&!x.w[L-1];if(z&&L>1&&((L-1)&1)!=ep)return;
      x.w[L]=1;x.L=L+1;if(m+2<=n)go(m+2,ep);if(!z){x.w[L]=0;go(m+1,ep);}x.L=L;}};
  int lim=min(n-4,26);
  for(int ep=0;ep<2;ep++){function<void(string,int)> p=[&](string s,int m){int L=s.size();if(m>=lim){st.push_back({s,ep});return;}bool z=L&&s.back()=='0';if(z&&L>1&&((L-1)&1)!=ep)return;p(s+"1",m+2);if(!z)p(s+"0",m+1);};p("",0);}
  #pragma omp parallel
  {long a=0,b=0,c=0;vector<string>e;
    #pragma omp for schedule(dynamic,1)
    for(size_t k=0;k<st.size();k++){R1 r{n,a,b,c,e};int m=0;r.x.L=st[k].first.size();for(int i=0;i<r.x.L;i++){r.x.w[i]=st[k].first[i]-'0';m+=1+r.x.w[i];}r.go(m,st[k].second);}
    #pragma omp critical
    {words+=a;pairs+=b;none+=c;for(auto&s:e)ex.push_back(s);}}
  printf("n=%d words %ld pairs %ld without usable cut %ld  %.0fs",n,words,pairs,none,omp_get_wtime()-t0);for(size_t i=0;i<ex.size()&&i<3;i++)printf("  [%s]",ex[i].c_str());puts("");}
