// base: the small cases of the any-slot theorem, by the same moves as the proof only:
//  exact lines (n<=E); x on slot 0 (zigzag); turning inside out; a chip = inside-out chain of small rings (s->e), then the rest.
// All half-comb words, both start types.  usage: base q E col lim   (col b: colour of bare nodes + leaves <= lim; col f: number of F nodes <= lim; col m: T+R <= lim, see below)
// prints every word with >=14 nodes and every slot missed except the middle one, and the short words with a missed slot off the middle.
#define LIB
#include "slots.cpp"
struct T:S{int y,sm;vector<unsigned>P;int dep(int s){return s<l?l-1-s:s-l;}
 void rec(int L){while(L>0&&used[L])L--; if(pos[x]>=0&&(pos[x]>=sm))return; if(pos[x]>=0&&pos[y]>=0&&(P[pos[x]]>>dep(pos[y])&1))return; if(L==0){P[pos[x]]|=1u<<dep(pos[y]);return;}
  for(int a=max(0,l-L);a<l&&a+L<n;a++){int b=a+L;int p=at[a],q=at[b];if(p>=0&&q>=0)continue;
   if(p>=0||q>=0){int r=p>=0?p:q,s=p>=0?b:a;int leafdone=0;for(int w:ad[r])if(pos[w]<0){if(ad[w].size()==1&&w!=y&&w!=x){if(leafdone)continue;leafdone=1;}vector<int>un;if(place(w,s,un))rec(L-1);unplace(w,un);}}
   else for(int u=0;u<n;u++)if(col[u]==0&&pos[u]<0)for(int w:ad[u])if(pos[w]<0){vector<int>un,u2;if(place(u,a,un)){if(place(w,b,u2))rec(L-1);unplace(w,u2);}unplace(u,un);}}}
 void go(int l_,int sm_){l=l_;sm=sm_;at.assign(n,-1);pos.assign(n,-1);used.assign(n+1,0);P.assign(l,0);rec(n-1);}};
map<string,array<unsigned char,8>> tab; // word -> for slot s: set of depths <=7
map<string,unsigned>exact;int q,E;int nn(const string&w){int n=0;for(char c:w)n+=1+c-'0';return n;}
const array<unsigned char,8>& ring(const string&w){return tab.at(w);}
void mk(){vector<string>all;function<void(string,int)>go=[&](string w,int f){if(nn(w)>E)return;if(w.size())all.push_back(w);int isF=(w.size()+f)%2;for(int a=0;a<=(isF?q:0);a++)go(w+char('0'+a),f);};go("",0);go("",1);
 sort(all.begin(),all.end());all.erase(unique(all.begin(),all.end()),all.end());vector<array<unsigned char,8>>R(all.size());vector<unsigned>exg(all.size(),1);
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<all.size();i++){auto&w=all[i];array<unsigned char,8>r{};if(w=="0")r[0]=1;else{vector<string>v;for(char c:w){string b="(";for(int k=0;k<c-'0';k++)b+="()";v.push_back(b+")");}T t;(S&)t=build(v);int y=0;for(size_t j=0;j+1<w.size();j++)y+=1+w[j]-'0';t.y=y;int L=0;for(int c:t.col)L+=c==0;t.go(L,99);for(int s=0;s<8&&s<L;s++)r[s]=t.P[s]&255;unsigned g=0;for(int s=0;s<L;s++)if(t.P[s])g|=1u<<s;exg[i]=g;}R[i]=r;}
 for(size_t i=0;i<all.size();i++)tab[all[i]]=R[i],exact[all[i]]=exg[i];fprintf(stderr,"rings of <=%d nodes: %zu words\n",E,all.size());}

typedef unsigned long long U; int maxs=0; // good[i] = bit t: x on slot t possible for the suffix; stored in a stack (index = letters from the end)
struct Suf{string w;vector<U>good;vector<int>B,P;bool F;}; // B[i],P[i]: beta/phi counts of the last i letters
string mode;int lim;
// mode m: T+R <= lim for the largest T <= phi/2, R = beta nodes after the T-th F node (what step reports for start F)
bool over(const string&w,bool F,int b,int p){if(mode=="b")return b>lim;if(mode=="f")return p>lim;int need=(p+1)/2,R=0,f=0;bool ty=F!=(w.size()%2==0);for(int i=w.size()-1;i>=0;i--,ty=!ty){if(ty){if(f==need)break;f++;R+=w[i]-'0';}else R++;}return p/2+R>lim;}
long total=0,fail=0,mid=0;
U compute(const string&w,bool F,const vector<U>&good,const vector<int>&Bc,const vector<int>&Pc,int beta,int phi){
 int k=w.size();int L=F?phi:beta;U g=1; // slot 0
 if(nn(w)<=E)return exact.at(w);
 vector<array<unsigned char,4>>D(k+1);D[0]={1,2,4,8};int cb=0,cp=0;
 vector<int>pre(k+1,0);for(int i=0;i<k;i++)pre[i+1]=pre[i]+1+w[i]-'0';
 for(int c=1;c<k;c++){bool isF=(c%2==1)==F; if(isF){cp++;cb+=w[c-1]-'0';}else cb++; D[c]={0,0,0,0};
  for(int i=c-1;i>=0&&pre[c]-pre[i]<=E;i--){auto&R=ring(w.substr(i,c-i));for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(D[i][z]>>e&1)D[c][z]|=R[e];}
  int lx=F?cp:cb,cy=isF?cp:cb;U G=good[k-c]; bool sF=(c%2==0)==F; int ls=sF?Pc[k-c]:Bc[k-c];
  for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(D[c][z]>>e&1){int t=lx-1-z,t2=cy-1-e;if(t>=0&&t2>=0&&t2<ls&&(G>>t2&1))g|=1ull<<t; if((z<ls)&&(e<64)&&(G>>e&1)&&e<ls)g|=1ull<<z;}}
 for(int t=0;t<L;t++)if(g>>t&1)g|=1ull<<(L-1-t);
 return g;}
void rec(string&w,bool F,vector<U>&good,vector<int>&Bc,vector<int>&Pc,vector<string>&out,long&tot,long&fl,long&md){
 // w starts with type F?F:B ; stats are in the vectors' back
 bool nF=!F;for(int a=0;a<=(nF?q:0);a++){int b=Bc.back()+(nF?a:1),p=Pc.back()+(nF?1:0);string z=char('0'+a)+w;if(over(z,nF,b,p))continue;
  U g=compute(z,nF,good,Bc,Pc,b,p);int L=nF?p:b;int n=b+p;tot++;
  for(int t=0;t<L;t++)if(!(g>>t&1)){if(2*t==L-1){if(n>=14)md++;}else{if(n>=14)fl++;out.push_back(string(n>=14?"MISS ":"short ")+(nF?"F ":"B ")+z+" n="+to_string(n)+" L="+to_string(L)+" slot "+to_string(t));}}
  good.push_back(g);Bc.push_back(b);Pc.push_back(p);rec(z,nF,good,Bc,Pc,out,tot,fl,md);good.pop_back();Bc.pop_back();Pc.pop_back();}}
int main(int c,char**v){q=atoi(v[1]);E=atoi(v[2]);mode=v[3];lim=atoi(v[4]);mk();
 // split by the last letters for threads
 vector<pair<string,bool>>roots; // (tail, type of its first letter)
 function<void(string,bool,int)>mkr=[&](string w,bool F,int d){roots.push_back({w,F});if(!d)return;for(int a=0;a<=(!F?q:0);a++)mkr(char('0'+a)+w,!F,d-1);};
 const int DEP=8; vector<string>out;
 #pragma omp parallel for schedule(dynamic,1)
 for(int r=0;r<(1<<20);r++){ // root code: last type, then letters of the last DEP nodes in base q+1 (0 for B)
  bool lastF=r&1;int x=r>>1;string w;bool ok=true;bool F=lastF;string z;for(int d=0;d<DEP&&ok;d++){int a=x%(q+1);x/=(q+1);bool ty=(d%2==0)?lastF:!lastF;if(!ty&&a)ok=false;z=char('0'+a)+z;}
  if(!ok||x)continue; // full tails of DEP letters; shorter words are handled as their prefixes below
  vector<U>good={0};vector<int>Bc={0},Pc={0};vector<string>o;long tt=0,fl=0,md=0;bool ok2=true;
  for(int d=0;d<DEP;d++){string s=z.substr(DEP-1-d);bool ty=(d%2==0)?lastF:!lastF;int a=s[0]-'0';int b=Bc.back()+(ty?a:1),p=Pc.back()+(ty?1:0);if(over(s,ty,b,p)){ok2=false;}
   U g=compute(s,ty,good,Bc,Pc,b,p);int L=ty?p:b,n=b+p;bool first=true;for(int e=0;e<DEP-1-d;e++)if(z[e]!='0')first=false; // report each short tail once
   if(first&&ok2){tt++;for(int t=0;t<L;t++)if(!(g>>t&1)){if(2*t==L-1){if(n>=14)md++;}else{if(n>=14)fl++;o.push_back(string(n>=14?"MISS ":"short ")+(ty?"F ":"B ")+s+" n="+to_string(n)+" L="+to_string(L)+" slot "+to_string(t));}}}
   good.push_back(g);Bc.push_back(b);Pc.push_back(p);}
  bool ty=((DEP-1)%2==0)?lastF:!lastF; if(ok2)rec(z,ty,good,Bc,Pc,o,tt,fl,md);
  #pragma omp critical
  {total+=tt;fail+=fl;mid+=md;for(auto&s:o)out.push_back(s);}}
 sort(out.begin(),out.end());printf("q=%d rings<=%d %s<=%d: %ld words; n>=14: slots missed off the middle %ld, middle missed %ld\n",q,E,mode.c_str(),lim,total,fail,mid);int k=0;for(auto&s:out)if(k++<4000)printf("  %s\n",s.c_str());}
