// step: the finite check behind the induction step of the any-slot theorem (WRITEUP section 3).
// Half-comb words: spine nodes are alternately bare (type B) and with 0..q leaves (type F).
// Colour beta = B nodes and all leaves; colour phi = F nodes.  Start type B: x has colour beta; start type F: colour phi.
// D_c(s) = depths e<=7 that chains of rings of <=E nodes give to the last node of the word up to cut c, x on slot s (0<=s<=3).
// State = letters and sets D over the last E nodes, phi (exact below PC = bx+4), g = beta - phi (exact while phi<PC, then capped at 6: a smaller g only loses options).
// At the cut where the count of x's colour reaches T, with R = what is left of colour beta after u, R>=T (we may turn the line inside out),
// it looks for a cut at most 6 letters further on (12 when T<=NS), ending at an F node, and s,e in D with
//   start B:  T' = phi_c - e,  R' = R - s ;   start F:  T' = T + s - e,  R' = R - dbeta ;   needed: 1<=T'<=R', 2T' != R'+1, R' > bx .
// For T<=NS also: x on slot T-1 of the chain as it stands, T' = e+1.
// phi<PC: every R from T to T+60 is tried (beyond that nothing changes: checked with the option that is valid for all large R).
// phi>=PC: one option valid for every R>=T, and a second one with another bad R that is valid there.
// prints the largest T+R with no option: the base case has to go that far.   usage: step q E bx
#define LIB
#include "slots.cpp"
struct T:S{int y,sm;vector<unsigned>P;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&(pos[x]>=sm))return; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;int leafdone=0;for(int w:ad[r])if(pos[w]<0){if(ad[w].size()==1&&w!=y&&w!=x){if(leafdone)continue;leafdone=1;}vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_,int sm_){l=l_;sm=sm_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};
map<string,array<unsigned char,8>> tab; // word -> for slot s: set of depths <=7
int q,E;int nn(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
const array<unsigned char,8>& ring(const string&w){return tab.at(w);}
void mk(){vector<string>all;function<void(string,int)>go=[&](string w,int f){if(nn(w)>E)return;if(w.size())all.push_back(w);int isF=(w.size()+f)%2;for(int a=0;a<=(isF?q:0);a++)go(w+char('0'+a),f);};go("",0);go("",1);
 sort(all.begin(),all.end());all.erase(unique(all.begin(),all.end()),all.end());vector<array<unsigned char,8>>R(all.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<all.size();i++){auto&w=all[i];array<unsigned char,8>r{};if(w=="0")r[0]=1;else{vector<string>v;for(char c:w){string b="(";for(int k=0;k<c-'0';k++)b+="()";v.push_back(b+")");}T t;(S&)t=build(v);int y=0;for(size_t j=0;j+1<w.size();j++)y+=1+w[j]-'0';t.y=y;int L=0;for(int c:t.col)L+=c==0;t.go(L,8);for(int s=0;s<8&&s<L;s++)r[s]=t.P[s]&255;}R[i]=r;}
 for(size_t i=0;i<all.size();i++)tab[all[i]]=R[i];fprintf(stderr,"rings of <=%d nodes: %zu words\n",E,all.size());}

#ifndef QMAX
#define QMAX 9000000
#endif
#ifndef SHOW
#define SHOW 12
#endif
#ifndef NS
#define NS 4
#define START {1,2,4,8}
#endif
struct St{string w;vector<array<unsigned char,NS>>D;short g,p;bool F0;int par;
 string key()const{string k=w+(F0?"F":"B")+char('a'+g)+char('a'+p);for(auto&d:D)for(auto c:d)k+=char(c);return k;}};
int PC;const int GC=6;
St nxt(const St&s,int a){St r;r.w=s.w+char('0'+a);r.D=s.D;array<unsigned char,NS>d{};int n=0;for(int i=r.w.size()-1;i>=0;i--){n+=1+r.w[i]-'0';if(n>E)break;auto&R=ring(r.w.substr(i));for(int z=0;z<NS;z++)for(int e=0;e<8;e++)if(s.D[i][z]>>e&1)d[z]|=R[e];}
 r.D.push_back(d);r.F0=!s.F0;r.p=min(PC,s.p+(s.F0?1:0));r.g=s.g+(s.F0?a-1:1);if(r.p>=PC)r.g=min<int>(r.g,GC);
 while(nn(r.w)>=E){r.w.erase(0,1);r.D.erase(r.D.begin());} return r;}
struct O{int s,e,dp,db;bool direct=false;}; // direct: x on slot T-1<=3 itself, chain of rings not turned: T' = e+1
map<array<int,3>,long>hist;
int main(int c,char**v){q=atoi(v[1]);E=atoi(v[2]);int bx=atoi(v[3]);PC=bx+4;mk();
 #pragma omp parallel for
 for(int F=0;F<2;F++){St s0;s0.D={START};s0.g=0;s0.p=0;s0.F0=F;s0.par=-1;unordered_map<string,int>seen;vector<St>Q={s0};seen[s0.key()]=1;long cases=0,bad=0;int worst=0,ms=0,mdb=0,mlook=0;set<string>show;
  auto path=[&](int h){string r;for(;h>=0;h=Q[h].par)if(Q[h].w.size())r=Q[h].w.back()+r;return r;};
  for(size_t h=0;h<Q.size();h++){const St s=Q[h];
   for(int a=0;a<=(s.F0?q:0);a++){int s0hi=F==0?(s.F0?a-1:0):(s.F0?0:-1);St t0=nxt(s,a);
     for(int z=0;z<=s0hi;z++){ // the letter takes the count to T+z
      int pr=s.p+(s.F0?1:0); int T; if(F==0)T=s.g+s.p+(s.F0?a:1)-z;else T=pr; bool ex=pr<PC;int DL=ex&&T<=NS?12:6;
      function<void(const St&,int,int,int,vector<O>,int)>go=[&](const St&t,int ds,int dp,int db,vector<O>opt,int dep){
       if(!t.F0&&ds<NS)for(int e=0;e<8;e++)if(t.D.back()[ds]>>e&1)opt.push_back({ds,e,dp,db}); // t.F0 false: last letter was F
       if(!t.F0&&ex&&T<=NS)for(int e=0;e<8;e++)if(t.D.back()[T-1]>>e&1)opt.push_back({ds,e,dp,db,true});
       int wr=0;bool ok=true;
       auto test=[&](int R,int TT,int pp){for(auto&o:opt){int Tn=o.direct?o.e+1:F==0?pp+o.dp-o.e:TT+o.s-o.e,Rn=F==0?R-o.s:R-o.db;if(Tn>=1&&Tn<=Rn&&2*Tn!=Rn+1&&Rn>bx)return true;}return false;};
       if(ex){for(int R=T;R<=T+60;R++)if(!test(R,T,pr)){ok=false;wr=T+R;}
         if(ok||dep==DL){bool inf=false;for(auto&o:opt)inf=true;if(!inf)ok=false,wr=9999;}
       }else{ok=false; int gg=s.g+(F==0?(s.F0?a-1:1):0); // lower bound for beta-phi at the reference cut
         for(auto&o:opt){int K0; if(F==0){ // valid for every R>=T=p+gg-z : p+dp-e <= R-s ; gg-z>=dp-e+s
             if(gg-z<o.dp-o.e+o.s||PC-o.s<=bx)continue; K0=2*(o.dp-o.e)+o.s-1; // bad R = 2p+K0
             for(auto&r:opt){int K=2*(r.dp-r.e)+r.s-1;if(K!=K0&&PC>=r.dp-r.e+r.s-K0&&PC+r.dp-r.e>=1&&2*PC+K0-r.s>bx)ok=true;}}
           else{ if(o.s-o.e+o.db>0||PC-o.db<=bx)continue; K0=2*(o.s-o.e)+o.db-1; // T+s-e<=R-db ; bad R=2T+K0
             for(auto&r:opt){int K=2*(r.s-r.e)+r.db-1;if(K!=K0&&PC>=r.s-r.e+r.db-K0&&2*PC+K0-r.db>bx)ok=true;}}}
         if(!ok)wr=9999;}
       if(ok||dep==DL){cases++;mlook=max(mlook,dep);for(auto&o:opt)ms=max(ms,o.s),mdb=max(mdb,o.db);if(!ok){bad++;
#ifdef HIST
 if(wr>=9999){
#pragma omp critical(h)
 hist[{F,min(T,40),pr}]++;}
#endif
worst=max(worst,wr);if(show.size()<3||wr>=9999)if(show.size()<SHOW)show.insert(path(h)+" + "+t.w.substr(max(0,(int)t.w.size()-dep-1))+" p="+to_string(pr)+" T+R="+to_string(wr));}return;}
       for(int b=0;b<=(t.F0?q:0);b++)go(nxt(t,b),ds+(F==0?(t.F0?b:1):(t.F0?1:0)),dp+(t.F0?1:0),db+(t.F0?b:1),opt,dep+1);};
      go(t0,z,0,0,{},0);}
     auto k=t0.key();if(!seen.count(k)){seen[k]=1;t0.par=h;Q.push_back(t0);}}
   if(Q.size()>QMAX){printf("too many states\n");break;}}
  #pragma omp critical
  {printf("q=%d rings<=%d start %s: %zu states, %ld cases, %ld without an option, all with T+R <= %d; look-ahead <= %d letters, s <= %d\n",q,E,F?"F":"B",Q.size(),cases,bad,worst,mlook,ms);if(worst>=9999)for(auto&x:show)printf("    %s\n",x.c_str());fflush(stdout);}}

#ifdef HIST
 for(auto&h:hist)printf("fail start %c T=%d p=%d: %ld\n",h.first[0]?'F':'B',h.first[1],h.first[2],h.second);
#endif
}
