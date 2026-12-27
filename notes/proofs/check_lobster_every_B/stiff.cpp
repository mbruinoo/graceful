// Is the exclusion of stiff sides needed?  (lobster_every_node_B_27dec.md, section 6)
//   stiff count    the whole-tree count with only v known: words with two stiff sides in which half of the places t are impossible
//   stiff smallest the smallest such word 0 alpha 0 beta 0 (alpha, beta over 1, 3) inside the sizes of Theorem 1
//   stiff search   small words with stiff sides where the count forbids nothing: does the search find every t?  (evidence only)
#include "lib.h"
static W rev(W s){reverse(s.begin(),s.end());return s;}
// v = spine node of letter i: which parities of t does the count allow?  bit 1 = even, bit 2 = odd
static int allowed(const W&w,int i){T t(w);int v=t.sp[i],s=t.side[v],r=0;for(int p=4;p<=5;p++)if(!excludedKnown(t,{{v,p}}))r|=1<<(p&1);return r;}
static W alt(int n,char first){W w;for(int i=0;i<n;i++)w+=(i%2==0)==(first=='0')?'0':'2';return w;}
int main(int c,char**v){string mode=v[1];
  if(mode=="count"){
    // kind I on both sides, v bare
    int bad=0,all=0;for(int k=0;k<20000;k++){W x,y;for(int j=8+RNG()%30;j;j--)x+=RNG()%2?'1':'3';for(int j=8+RNG()%30;j;j--)y+=RNG()%2?'1':'3';W w="0"+x+"0"+y+"0";int i=x.size()+1;T t(w);int a=allowed(w,i),want=1<<(((t.sz[0]-1)*(t.sz[1]-1))&1);all++;bad+=a!=want;}
    printf("words 0 alpha 0 beta 0, alpha and beta over 1, 3: %d tested, %d in which the count does NOT force t = (A-1)(C-1) mod 2\n",all,bad);
    // v = the middle of the only leg of 2 nodes: the same off the spine
    int bad2=0,all2=0;for(int k=0;k<20000;k++){W x,y;for(int j=8+RNG()%30;j;j--)x+=RNG()%2?'1':'3';for(int j=8+RNG()%30;j;j--)y+=RNG()%2?'1':'3';W w="0"+x+"2"+y+"0";int i=x.size()+1;T t(w);int v=t.sp[i]+1;/* first node of the leg */
      int r=0;for(int p=4;p<=5;p++)if(!excludedKnown(t,{{v,p}}))r|=1<<(p&1);all2++;bad2+=t.adj[v].size()!=2||r!=(1<<(((t.sz[0]-1)*(t.sz[1]-1))&1));}
    printf("words 0 alpha 2 beta 0, v the middle of the leg: %d tested, %d in which its place is not forced mod 2\n",all2,bad2);bad+=bad2;
    // kind II endings, both sides: outer ends "... 2 1" or "... 0 0", v of any letter
    map<string,int>cnt;map<string,string>ex;for(int a=8;a<=15;a++)for(int b=8;b<=15;b++)for(char fx:{'0','2'})for(char fy:{'0','2'})for(const char*ex1:{"21","00"})for(const char*ey:{"21","00"})for(char l='0';l<='3';l++){
      W x=alt(a,fx),y=alt(b,fy);/* read outward */ if(x.back()!=(string(ex1)=="21"?'0':'2'))continue;if(y.back()!=(string(ey)=="21"?'0':'2'))continue;x+=ex1;y+=ey;W w=rev(x)+l+y;if(w.find("000")!=W::npos)continue;int r=allowed(w,x.size());if(r==1||r==2){string key=string("v=")+l+" ends "+ex1+","+ey;cnt[key]++;if(!ex.count(key))ex[key]=w;}}
    for(auto&k:cnt)printf("  %s: parity of t forced in %d words, e.g. %s \n",k.first.c_str(),k.second,ex[k.first].c_str());
    printf("kind II on both sides: %zu (v, ending) cases with a forced parity\n",cnt.size());return bad>0;}
  if(mode=="smallest"){ // only the numbers of 1s and 3s, on the two colour classes of the spine, matter
    int best=1e9;W bw;for(int a=20;a<=130;a++)for(int b=20;b<=a;b++){ // a, b letters; x, y = how many letters are 3, put first on v's colour
      for(int k=0;k<=a+b;k++){W al(a,'1'),be(b,'1');int left=k;for(int pass=0;pass<2&&left;pass++){for(int i=pass;i<a&&left;i+=2)al[i]='3',left--;for(int i=(a+pass)&1;i<b&&left;i+=2)be[i]='3',left--;}
        if(left)continue;W w="0"+al+"0"+be+"0";int n=nodes(w);if(n>=best)continue;int i=a+1;T t(w);int R=t.sz[t.side[t.sp[i]]];if(R<119||nodes(w.substr(0,i))<50||nodes(w.substr(i+1))<50)continue;
        int par=((t.sz[0]-1)*(t.sz[1]-1))&1;bool ex=false;for(int p=59;p<=R-60;p++)ex|=(p&1)!=par;if(!ex)continue;best=n;bw=w;}}
    T t(bw);int i=bw.find('0',1);int R=t.sz[t.side[t.sp[i]]];int p=59;while((p&1)==(((t.sz[0]-1)*(t.sz[1]-1))&1))p++;
    printf("smallest found: %d nodes, R = %d, v = spine node of letter %d, place t = %d impossible (count with t alone: %s)\n  %s\n",best,R,i,p,excludedKnown(t,{{t.sp[i],p}})?"excluded":"NOT excluded",bw.c_str());return 0;}
  // search, to the end: every word below with stiff side(s), v a spine node, every place from 2 to R-3 that the count allows
  long asked=0,yes=0,no=0,out=0;vector<W>side13={"1110","1310","3110","3130","11110","11310","13130"},mix={"1210","0213","2001","3102","12031","20130"};
  for(int kind=0;kind<3;kind++)for(auto&x0:(kind==1?side13:mix))for(auto&y:side13){char mid=kind==0?'0':'1';W x=x0;W w=rev(x)+mid+y;if(w.find("000")!=W::npos)continue;int n=nodes(w);if(n>24)continue;T t(w);int node=t.sp[x.size()],R=t.sz[t.side[node]];
    for(int p=2;p<=R-3;p++){if(excludedKnown(t,{{node,p}}))continue;asked++;int z=-1;for(int k=0;k<40&&z<0;k++){Search S(t,n-2,(k<30?20000:4000000));vector<int>un;S.put(node,p,un);z=S.rec(0);if(z==1&&(!isAlpha(t,S.pl)||S.pl[node]!=p)){puts("BAD");return 1;}}
      if(z==1)yes++;else if(z==0){no++;printf("IMPOSSIBLE though the count allows it: %s (%d nodes), v = spine node of letter %zu, place %d of %d\n",w.c_str(),n,x.size(),p,R);}else out++;}}
  printf("small lobsters with stiff sides: %ld places asked, %ld found, %ld impossible, %ld search gave up\n",asked,yes,no,out);return 0;}
