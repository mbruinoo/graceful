// Two arms with ARBITRARY words over an alphabet, growing at once.   usage: fork OUT M T G letter ..
// M = most nodes in a ring, T = largest depth, G = bits of the depths from which one arm alone can go on (from spine.cpp, start {t}).
// State: (side, depth) of the two open ends.  H = largest set of states such that from every state of H and every pair of words (each either ended or
// going on) some ring takes a piece of either or both words and lands in H (both arms going on), or on a depth in G for the arm that goes on (the other
// one ended), or anywhere (both ended).  Chains of rings are looked for as far as the words are revealed (LA nodes each); a landing in H must leave at
// least R letters of each word.   Rings used go to OUT.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;int MX,T;vector<string>L;typedef string W;typedef vector<int> Ln;
struct F{int n=0,par[40],col[40],nb[40][40],dg[40],pt[2],rt[2],lab[40],at[90],O,m,p;bool ul[40];long nod,lim;mt19937_64 g;map<int,Ln>*out;int sd[2],t[2];bool cut;
 void addn(int q){par[n]=q;dg[n]=0;if(q>=0){nb[q][dg[q]++]=n;nb[n][dg[n]++]=q;col[n]=!col[q];}n++;}
 void build(const W&a,const W&b){n=0;addn(-1);addn(-1);col[0]=sd[0];col[1]=sd[1];for(int k=0;k<2;k++){pt[k]=k;for(char c:k?b:a){vector<int>st;int root=n;for(char x:L[(int)c])if(x=='('){addn(st.empty()?pt[k]:st.back());st.push_back(n-1);}else st.pop_back();pt[k]=root;}}m=n-2;p=0;for(int k=2;k<n;k++)p+=!col[k];O=T+2;}
 int key(){int r=0;for(int a=0;a<2;a++){int x=lab[pt[a]]-O,d=pt[a]<2?t[a]+(sd[a]?m-p:p):x<p?p-1-x:x-p;if(d>T)d=T+1;r=r*2+col[pt[a]];r=r*(T+2)+d;}return r;}
 void rec(int l){while(l>0&&ul[l])l--;if(++nod>lim){cut=true;return;}if(!l){for(int k=2;k<n;k++)if(lab[k]<0)return;int k=key();if(!out->count(k)){Ln Q(n-1);for(int q=2;q<n;q++)Q[q-2]=lab[q]-O;Q[n-2]=p;(*out)[k]=Q;}return;}
  struct Mv{int u,x,w,y;};vector<Mv>mv;size_t M1;
  for(int u=0;u<n;u++)if(lab[u]>=0){bool lf=false;int x=col[u]?lab[u]-l:lab[u]+l,z=x-O;if(z<0||z>=m||(z<p)==(bool)(!col[u])||at[x]>=0)continue;for(int q=0;q<dg[u];q++){int w=nb[u][q];if(w<2||lab[w]>=0)continue;if(dg[w]==1&&w!=pt[0]&&w!=pt[1]){if(lf)continue;lf=true;}mv.push_back({w,x,-1,0});}}M1=mv.size();
  for(int x=max(0,p-l);x<p&&x+l<m;x++)if(at[x+O]<0&&at[x+l+O]<0)for(int u=2;u<n;u++)if(lab[u]<0&&!col[u])for(int q=0;q<dg[u];q++){int w=nb[u][q];if(w>=2&&lab[w]<0)mv.push_back({u,x+O,w,x+l+O});}
  shuffle(mv.begin(),mv.begin()+M1,g);shuffle(mv.begin()+M1,mv.end(),g);
  for(auto&v:mv){int us[40],k=0;bool ok=true;auto put=[&](int u,int x){lab[u]=x;at[x]=u;for(int q=0;q<dg[u]&&ok;q++){int w=nb[u][q];if(lab[w]>=0){int d=abs(lab[w]-x);if(d>l||ul[d]){ok=false;break;}ul[d]=true;us[k++]=d;}}};put(v.u,v.x);if(ok&&v.w>=0)put(v.w,v.y);if(ok)rec(l);while(k)ul[us[--k]]=false;lab[v.u]=-1;at[v.x]=-1;if(v.w>=0)lab[v.w]=-1,at[v.y]=-1;if(cut)return;}}
 void run(int tries,long Lm){for(int z=0;z<tries;z++){fill(lab,lab+40,-1);fill(at,at+90,-1);fill(ul,ul+40,false);for(int a=0;a<2;a++)lab[a]=O+(sd[a]?m+t[a]:-1-t[a]);nod=0;lim=Lm;cut=false;rec(m);if(!cut)return;}}};
int main(int c,char**v){int BT=getenv("BT")?atoi(getenv("BT")):5,BL=getenv("BL")?atoi(getenv("BL")):2500;MX=atoi(v[2]);T=atoi(v[3]);int G1=atoi(v[4]);for(int i=5;i<c;i++)L.push_back(v[i]);int A=L.size(),D=T+2;
 vector<W>S;vector<int>Z;{vector<pair<W,int>>q{{"",0}};for(size_t i=0;i<q.size();i++){auto x=q[i];S.push_back(x.first);Z.push_back(x.second);for(int a=0;a<A;a++){int z=x.second+count(L[a].begin(),L[a].end(),'(');if(z<=MX)q.push_back({x.first+char(a),z});}}}
 map<W,int>id;for(size_t i=0;i<S.size();i++)id[S[i]]=i;int nS=S.size();
 auto sid=[&](int s0,int t0,int s1,int t1){return ((s0*D+t0)*2+s1)*D+t1;};vector<array<int,4>>ST;for(int a=0;a<2;a++)for(int b=0;b<=T;b++)for(int e=0;e<2;e++)for(int d=0;d<=T;d++)ST.push_back({a,b,e,d});
 // result sets for (state, word, word); kept: map key -> line
 struct J{int s,a,b;};vector<J>jb;for(size_t s=0;s<ST.size();s++)for(int a=0;a<nS;a++)for(int b=0;b<nS;b++)if(Z[a]+Z[b]<=MX&&(a||b))jb.push_back({(int)s,a,b});unordered_map<long,map<int,Ln>>R;vector<map<int,Ln>>res(jb.size());
 #pragma omp parallel for schedule(dynamic,8)
 for(size_t q=0;q<jb.size();q++){F f;f.g.seed(q);auto&s=ST[jb[q].s];f.sd[0]=s[0];f.t[0]=s[1];f.sd[1]=s[2];f.t[1]=s[3];f.out=&res[q];f.build(S[jb[q].a],S[jb[q].b]);f.run(BT,BL);}
 auto K=[&](int s,int a,int b){return ((long)s*nS+a)*nS+b;};for(size_t q=0;q<jb.size();q++)if(!res[q].empty())R[K(jb[q].s,jb[q].a,jb[q].b)]=move(res[q]);
 printf("%zu states, %d words, %zu rings asked, %zu kinds found\n",ST.size(),nS,jb.size(),R.size());
 set<int>H;for(auto&s:ST)H.insert(sid(s[0],s[1],s[2],s[3]));map<int,int>ix;for(size_t i=0;i<ST.size();i++)ix[sid(ST[i][0],ST[i][1],ST[i][2],ST[i][3])]=i;
 set<pair<long,int>>used;W wa,wb;int r=getenv("R")?atoi(getenv("R")):2;
 // words given as far as revealed; ea: word a ends there. true when some chain of rings settles it
 map<tuple<int,W,bool,W,bool>,bool> memo;auto nz=[&](const W&w){int z=0;for(char x:w)z+=count(L[x].begin(),L[x].end(),'(');return z;};
 function<bool(int,W,bool,W,bool)>ok=[&](int s,W a,bool ea,W b,bool eb)->bool{auto key=make_tuple(s,a,ea,b,eb);auto it=memo.find(key);if(it!=memo.end())return it->second;
   vector<tuple<int,W,W,long,int>>nxt;for(int pass=0;pass<1;pass++)for(size_t i=0;i<=a.size();i++)for(size_t j=0;j<=b.size();j++){if(!i&&!j)continue;auto u=id.find(a.substr(0,i)),w=id.find(b.substr(0,j));if(u==id.end()||w==id.end())break;auto f=R.find(K(s,u->second,w->second));if(f==R.end())continue;bool da=ea&&i==a.size(),db=eb&&j==b.size();W ra=a.substr(i),rb=b.substr(j);
    for(auto&e:f->second){int k=e.first,t1=k%D,s1=k/D%2,t0=k/D/2%D,s0=k/D/2/D;bool g=da&&db?true:da?(t1<=T&&G1>>t1&1):db?(t0<=T&&G1>>t0&1):H.count(k)&&(int)ra.size()>=r&&(int)rb.size()>=r;if(g){used.insert({f->first,k});return memo[key]=true;}
      if(da)s0=t0=0;if(db)s1=t1=0;if(t0>T||t1>T)continue;nxt.push_back({ix[sid(s0,t0,s1,t1)],ra,rb,f->first,k});}}
   memo[key]=false;for(auto&x:nxt)if((get<1>(x).size()||get<2>(x).size())&&ok(get<0>(x),get<1>(x),ea,get<2>(x),eb)){used.insert({get<3>(x),get<4>(x)});return memo[key]=true;}return false;};
 int LA=getenv("LA")?atoi(getenv("LA")):MX;vector<string>*ex=0;
 function<bool(int,W,bool,W,bool,int)>play=[&](int s,W a,bool ea,W b,bool eb,int q)->bool{if((ea?(int)a.size()>=q:true)&&(eb?(int)b.size()>=q:true)&&ok(s,a,ea,b,eb))return true;if(ea&&(int)a.size()<q||eb&&(int)b.size()<q)return true;int za=nz(a),zb=nz(b);
   bool oa=!ea&&za<LA,ob=!eb&&zb<LA;if(!oa&&!ob){wa=a;wb=b;if(ex){string x;for(char y:a)x+=L[y]+" ";x+=ea?"|":".. |";for(char y:b)x+=" "+L[y];if(!eb)x+=" ..";ex->push_back(x);return true;}return false;}bool first=oa&&(!ob||za<=zb);W&x=first?a:b;bool&e=first?ea:eb;
   if(!(x.empty())){e=true;if(!play(s,a,ea,b,eb,q))return false;e=false;}for(int l=0;l<A;l++){x.push_back(l);if(!play(s,a,ea,b,eb,q))return false;x.pop_back();}return true;};
 while(true){vector<int>rm;used.clear();memo.clear();for(int h:H){auto&s=ST[ix[h]];if(!play(ix[h],"",false,"",false,r)){rm.push_back(h);if(getenv("V")){printf("  %c%d%c%d out:",s[0]?'H':'L',s[1],s[2]?'H':'L',s[3]);for(char x:wa)printf(" %s",L[x].c_str());printf(" |");for(char x:wb)printf(" %s",L[x].c_str());puts("");}}}if(getenv("V"))printf("round: %zu of %zu states drop\n",rm.size(),H.size());if(rm.empty())break;for(int h:rm)H.erase(h);if(H.empty())break;}
 // the start: both arms on one node at depth 0 (L0L0), every pair of words
 {vector<string>E;ex=&E;play(ix[sid(0,0,0,0)],"",false,"",false,1);printf("from L0L0: %zu pairs of words not settled:",E.size());for(size_t q=0;q<E.size()&&q<12;q++)printf(" %s ;",E[q].c_str());puts("");}
 printf("home states %zu:",H.size());for(int h:H){auto&s=ST[ix[h]];printf(" %c%d%c%d",s[0]?'H':'L',s[1],s[2]?'H':'L',s[3]);}printf("\nrings used %zu\n",used.size());
 if(getenv("ALL"))for(auto&x:R)for(auto&e:x.second)if(e.first%D<=T&&e.first/D/2%D<=T)used.insert({x.first,e.first}); // all rings, not only the ones needed
 if(H.size()){ofstream o(v[1]);o<<"letters";for(auto&x:L)o<<" "<<x;o<<"\nG "<<G1<<"\nhome";for(int h:H){auto&s=ST[ix[h]];o<<" "<<s[0]<<s[1]<<s[2]<<s[3];}o<<"\n";int mxz=0;auto ws=[&](const W&w){string r;for(char x:w)r+=(r.empty()?"":",")+to_string(int(x));return r.empty()?string("-"):r;};
  for(auto&u:used){int b=u.first%nS,a=u.first/nS%nS,s=u.first/nS/nS;mxz=max(mxz,Z[a]+Z[b]);auto&l=R[u.first][u.second];o<<"F "<<ST[s][0]<<" "<<ST[s][1]<<" "<<ST[s][2]<<" "<<ST[s][3]<<" "<<ws(S[a])<<" "<<ws(S[b]);for(int x:l)o<<" "<<x;o<<"\n";}printf("longest ring used %d\n",mxz);}}
