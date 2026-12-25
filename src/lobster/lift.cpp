// lift.cpp: every word (letters 0,1,2, no 000) with n nodes, M < n <= 2M, one cut into two pieces of the exact tables to M nodes. Rows p < KP.
// Output per class (first step on side of last?, G, H): the places q that every word meets by such a cut, or that parity excludes.
// With LO given, demands with q >= LO (and depth >= LO not asked) that no cut serves are searched; the table then holds them if every word is served.
// usage: lift TABLEPREFIX M n KP OUT [LO] [budget]
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "solve.h"
static string str(U c){string s;while(c>1){s+=char('0'+(c&3));c>>=2;}reverse(s.begin(),s.end());return s;}
struct E{u32 off;unsigned char A,G,H;};static vector<u32> D;static vector<U> keys;static vector<E> es;static vector<u32> ht;static U hm;
static u32 look(U k){U h=(k*0x9E3779B97F4A7C15ull)>>20&hm;while(ht[h]){if(keys[ht[h]-1]==k)return ht[h];h=(h+1)&hm;}return 0;}
int main(int c,char**v){int M=atoi(v[2]),n=atoi(v[3]),KP=atoi(v[4]);int LO=c>6?atoi(v[6]):99;U bud=c>7?atoll(v[7]):50000;
 for(int k=1;k<=M;k++){FILE*f=fopen((string(v[1])+to_string(k)).c_str(),"rb");U w;int A;while(fread(&w,8,1,f)==1){if(fread(&A,4,1,f)!=1)abort();E e;e.off=D.size();e.A=A;D.resize(D.size()+A);if((int)fread(&D[e.off],4,A,f)!=A)abort();int s[2]={0,0},i=0;string x=str(w);for(char ch:x){s[i]+=1+(ch=='2');s[1-i]+=ch>='1';i=1-i;}e.G=s[1-i];e.H=s[i];keys.push_back(w);es.push_back(e);}fclose(f);}
 hm=1;while(hm<keys.size()*2)hm*=2;ht.assign(hm,0);hm--;for(size_t i=0;i<keys.size();i++){U h=(keys[i]*0x9E3779B97F4A7C15ull)>>20&hm;while(ht[h])h=(h+1)&hm;ht[h]=i+1;}
 typedef map<array<int,3>,vector<U>> Tb;Tb R;mutex mu;atomic<long> words(0),miss(0),par(0),srch(0),yes(0),imp(0),opn(0);
 // starting prefixes of about 8 nodes shared among threads
 vector<string> st;{vector<string> q{""};while(!q.empty()){string w=q.back();q.pop_back();int k=0;for(char ch:w)k+=1+ch-'0';if(k>=8){st.push_back(w);continue;}for(char l='0';l<'3';l++){string z=w+l;if(z.find("000")==string::npos)q.push_back(z);}}}
 atomic<int> nx(0);auto work=[&](int th){mt19937 rng(th+3);Tb L;string w;
   auto leaf=[&]{words++;int len=w.size();vector<int> pn(len+1,0);U code=1;static thread_local u32 pi[80],si[80];for(int i=0;i<len;i++){pn[i+1]=pn[i]+1+w[i]-'0';}
     for(int i=1;i<=len&&pn[i]<=M;i++){code=code*4+(w[i-1]-'0');pi[i]=look(code);}
     int s[2]={0,0};for(int i=0;i<len;i++){s[i&1]+=1+(w[i]=='2');s[1-(i&1)]+=w[i]>='1';}int lp=(len-1)&1,G=s[lp],H=s[1-lp],A=s[0];U r[16]={0};
     U sc=0;for(int k=len-1;k>=1;k--){sc|=(U)(w[k]-'0')<<(2*(len-1-k));int ny=n-pn[k];if(ny>M)break;if(pn[k]>M)continue;u32 a=pi[k],b=look(sc|1ull<<(2*(len-k)));const E&x=es[a-1],&y=es[b-1];bool zl=((k-1)&1)==lp;int P=x.G,Gx=zl?x.G:x.H;const u32*yd=&D[y.off],*xd=&D[x.off];for(int p=0;p<KP&&p<x.A;p++)for(u32 m=xd[p];m;m&=m-1){int d=P-1-__builtin_ctz(m);if(d<y.A)r[p]|=(U)yd[d]<<Gx;}}
     auto&t=L[{(int)(lp==0),G,H}];if(t.empty())t.assign(KP,~0ull>>(64-G));for(int p=0;p<KP&&p<A;p++){U ms=t[p]&~r[p];if(lp==0)ms&=~(1ull<<p);if(!ms)continue;Tree g(w);for(;ms;ms&=ms-1){int q=__builtin_ctzll(ms);Demand d;d.add(g.sp[0],p);d.add(g.sp[len-1],q);int why=g.reason(d);if(why==1){par++;continue;}miss++;if(why==0&&q>=LO){srch++;int z=solve(g,d,rng,bud);if(z==1){yes++;continue;}if(z==0)imp++;else opn++;}t[p]&=~(1ull<<q);}}};
   function<void(int)> go=[&](int left){if(!left){leaf();return;}int Ln=w.size();for(int l=0;l<3&&l<left;l++){if(!l&&Ln>1&&w[Ln-1]=='0'&&w[Ln-2]=='0')continue;w+=char('0'+l);go(left-1-l);w.pop_back();}};
   for(;;){int i=nx++;if(i>=(int)st.size())break;w=st[i];int k=0;for(char ch:w)k+=1+ch-'0';go(n-k);}
   lock_guard<mutex> l(mu);for(auto&e:L){auto&t=R[e.first];if(t.empty())t=e.second;else for(int p=0;p<KP;p++)t[p]&=e.second[p];}};
 vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work,k);for(auto&x:h)x.join();
 FILE*f=fopen(v[5],"w");for(auto&e:R){fprintf(f,"%d %d %d",e.first[0],e.first[1],e.first[2]);for(U x:e.second)fprintf(f," %llx",x);fprintf(f,"\n");}fclose(f);
 printf("n=%d words=%ld parity=%ld not served (while still in the table)=%ld searched=%ld yes=%ld impossible=%ld open=%ld |",n,(long)words,(long)par,(long)miss,(long)srch,(long)yes,(long)imp,(long)opn);
 for(auto&e:R){int G=e.first[1],w=0;for(int p=0;p<3&&p<KP;p++){U m=e.second[p];if(e.first[0])m|=1ull<<p;int q=G;while(q>0&&(m>>(q-1)&1))q--;w=max(w,q);}printf(" %d/%d:%d",e.first[0],G,w);}puts("");}
