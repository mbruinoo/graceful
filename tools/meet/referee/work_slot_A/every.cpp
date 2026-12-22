// every N [E] [mode]: every half-comb word (0..2 leaves on alternate nodes, both kinds first), every slot of x1.
// mode n (default): words with <= N nodes.  mode b: bare nodes + leaves <= N.  mode m: T+R <= N for some T (the F part of the base).
// builds the line, tests it from the definition (and that x1 stands on that slot, and that a throat exists).  Slots the moves miss go to the exact search.
#include "ref.h"
unordered_map<string,Ring> RT;int RE;
int LIM;char MODE='n';
bool over(const string&w,bool F){if(MODE=='n')return nn(w)>LIM;int b=0,p=0;bool t=F;for(char c:w){if(t)p++,b+=c-'0';else b++;t=!t;}if(MODE=='b')return b>LIM;
 int T=p/2;if(!T)return false;int seen=0,R=0;t=F;for(char c:w){if(seen==T)R+=t?c-'0':1;if(t&&seen<T)seen++;t=!t;}return T+R>LIM;} // T = largest count asked for; T+R falls as T grows
int main(int c,char**v){int N=atoi(v[1]),E=c>2?atoi(v[2]):12;LIM=N;if(c>3)MODE=v[3][0];if(MODE!='n')N=100;mkrings(E,2);fprintf(stderr,"rings %zu\n",RT.size());
 vector<array<long,8>>S(N+1);vector<string>rep;long wrong=0;
 // tasks: tails of DEP letters (both kinds of last letter)
 const int DEP=N>24?10:1;struct Tk{string w;bool F;};vector<Tk>tk;vector<pair<string,bool>>shortw;
 function<void(string,bool)>g=[&](string w,bool F){if(w.size()&&over(w,F))return;if((int)w.size()==DEP){tk.push_back({w,F});return;}if(w.size())shortw.push_back({w,F});for(int a=0;a<=(!F||w.empty()?2:0);a++){if(w.empty()){break;}g(char('0'+a)+w,!F);}};
 g("0",false);for(int a=0;a<3;a++)g(string(1,'0'+a),true);
 auto one=[&](Arm&A,bool F,vector<array<long,8>>&s,vector<string>&rp,long&wr){int i=A.T.size()-1;Tail&t=A.T[i];int n=t.n,l=t.l[0];s[n][0]++;vector<pair<int,int>>Ed;wedges(t.w,0,-1,Ed);
  for(int k=0;k<l;k++){bool mid=2*k==l-1;const Line*L=A.line(i,k);Line tmp;s[n][1]++;
   if(!L){ // exact
    s[n][mid?3:2]++;if(mid&&MODE!='n')continue;Exact X(t.w,k,mid?2000000:2000000000L);int r=X.run();if(r==1){tmp=X.sol;for(auto&a:tmp.a)for(auto&u:a)u=A.glob(i,0,u);L=&tmp;if(!mid)rp.push_back("moves miss, search finds: "+string(F?"F ":"B ")+t.w+" n="+to_string(n)+" slot "+to_string(k));}
    else{s[n][mid?(r?6:5):4]++;if(!mid||n>=11)rp.push_back(string(r?"UNDECIDED ":"NONE ")+(mid?"middle ":"OFF-MIDDLE ")+(F?"F ":"B ")+t.w+" n="+to_string(n)+" l="+to_string(l)+" slot "+to_string(k));continue;}}
   if(L->a[0].size()!=(size_t)l||L->a[0][k]!=A.T[i-1].n||!graceful(order(*L),Ed))wr++;
   // throat: every edge has one end in each list
   vector<char>sd(n);for(int u:L->a[1])sd[u]=1;for(auto&e:Ed)if(sd[e.first]==sd[e.second]){wr++;break;}}};
 for(auto&x:shortw){Arm A(x.first);one(A,x.second,S,rep,wrong);}
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<tk.size();z++){Arm A(tk[z].w);vector<array<long,8>>s(N+1);for(auto&a:s)a.fill(0);vector<string>rp;long wr=0;
  function<void(bool)>rec=[&](bool F){one(A,F,s,rp,wr);for(int a=0;a<=(!F?2:0);a++)if(!over(char('0'+a)+A.T.back().w,!F)){A.push('0'+a);rec(!F);A.T.pop_back();}};rec(tk[z].F);
  #pragma omp critical
  {for(int n=0;n<=N;n++)for(int k=0;k<8;k++)S[n][k]+=s[n][k];wrong+=wr;rep.insert(rep.end(),rp.begin(),rp.end());}}
 sort(rep.begin(),rep.end());long W=0,SL=0;puts(" n   words  slots | moves miss: off-middle, middle | no line: off-middle, middle, middle undecided");for(int n=1;n<=N;n++)if(S[n][0]){W+=S[n][0];SL+=S[n][1];printf("%2d %ld %ld | %ld %ld | %ld %ld %ld\n",n,S[n][0],S[n][1],S[n][2],S[n][3],S[n][4],S[n][5],S[n][6]);}
 printf("total %ld words, %ld slots, wrong lines %ld\n",W,SL,wrong);for(auto&x:rep)puts(x.c_str());}
