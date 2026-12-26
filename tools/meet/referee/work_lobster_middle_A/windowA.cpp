// Window lemma (MIDDLE.md section 4), referee A's program, written from the text.
// p, q are huge, so the letters leaving at the front and entering at the back are independent,
// except that each of the two strings is itself a legal word (no 000, no regular stretch of REG letters).
// State: front history, side of the next front letter, back history, da = a(M')-p in {1,2}, o = q-b(M') (capped at CAP).
#include <bits/stdc++.h>
using namespace std;
static int REG=6; const int CAP=10,H=6;
int own(int l){return l==0?1:l==1?1:2;} int oth(int l){return l==0?0:1;}
int na(int l,int s){return s==0?own(l):oth(l);} int nb(int l,int s){return s==1?own(l):oth(l);}
bool okw(const string&w){ // legal last letters
  int n=w.size(); if(n>=3&&w[n-1]=='0'&&w[n-2]=='0'&&w[n-3]=='0')return false;
  if(n>=REG){bool one=1,alt=1; for(int i=n-REG;i<n;i++){ if(w[i]!='1')one=0; if(w[i]=='1')alt=0; if(i>n-REG&&(w[i]==w[i-1]))alt=0;} if(one||alt)return false;}
  return true;}
string push(string h,int l,int keep){h+=char('0'+l); if((int)h.size()>keep)h=h.substr(h.size()-keep); return h;}
struct S{string f;int fs;string b;int bs,da,o; bool operator<(const S&x)const{return tie(f,fs,b,bs,da,o)<tie(x.f,x.fs,x.b,x.bs,x.da,x.o);}};
// good: some shorter run M from the same start has a=p and b<=q-1. returns letters dropped, 0 = bad, -1 = history too short
int good(const S&s){int a=s.da,o=s.o,side=s.bs^1;/*side of last letter; bs = side of next*/ int k=0;
  for(int i=(int)s.b.size()-1;i>=0;i--){int l=s.b[i]-'0'; a-=na(l,side); o+=nb(l,side); side^=1;k++; if(a<0)return 0; if(a==0&&o>=1)return k;} return -1;}
void norm(vector<S>&out,S s){ if(s.o>=CAP)s.o=CAP; out.push_back(s);}
void app(vector<S>&out,S s){ if(s.da>=1){norm(out,s);return;}
  for(int l=0;l<3;l++){S t=s;t.b+=char('0'+l);if(!okw(t.b))continue; if((int)t.b.size()>max(H,REG-1))t.b=t.b.substr(1); t.da+=na(l,s.bs);t.o-=nb(l,s.bs);t.bs^=1;app(out,t);} }
int main(int c,char**v){ if(c>1)REG=atoi(v[1]); int K=max(H,REG-1);
  vector<string> W[12]; W[0]={""}; for(int n=1;n<=K;n++)for(auto&w:W[n-1])for(int l=0;l<3;l++){string t=w+char('0'+l);if(okw(t))W[n].push_back(t);}
  set<S> cur; int mx=0; long light=0; set<tuple<int,int,int,int,string>> badsmall;
  for(auto&b:W[K])for(int bs=0;bs<2;bs++)for(int da=1;da<=2;da++){ if(na(b.back()-'0',bs^1)<da)continue;
    for(int o=0;o<=CAP;o++)for(int fs=0;fs<2;fs++){S s{"",fs,b,bs,da,o};light++;int g=good(s);if(g<0){puts("history short");return 1;} if(g)mx=max(mx,g);else{cur.insert(s);badsmall.insert({fs,bs,da,min(o,4),b.substr(K-4)});}}}
  printf("light states %ld, bad %zu (in the text's coordinates: %zu); most letters dropped %d\n",light,cur.size(),badsmall.size(),mx);
  for(int k=1;k<40;k++){printf("runs of %d bad light windows: %zu states\n",k,cur.size()); if(cur.empty())break; set<S> nx;
    for(auto&s:cur)for(int l=0;l<3;l++){string f=s.f+char('0'+l);if(!okw(f))continue; if((int)f.size()>REG-1)f=f.substr(1);
      S t=s;t.f=f;t.fs^=1;t.da-=na(l,s.fs);t.o+=nb(l,s.fs); vector<S> in,out; in.push_back(t);
      if(s.o==CAP)for(int e=1;e<=12;e++){S u=t;u.o+=e;in.push_back(u);} // capped: true value may be larger
      for(auto&u:in)app(out,u); for(auto&u:out)if(u.o>=0&&good(u)==0)nx.insert(u);}
    if(k==4||k==5||k==6){int j=0;for(auto&s:nx)if(j++<3)printf("   e.g. removed %s, back %s da %d o %d\n",s.f.c_str(),s.b.c_str(),s.da,s.o);}
    cur=nx;}
}
