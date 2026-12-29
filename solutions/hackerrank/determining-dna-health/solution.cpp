#include <bits/stdc++.h>
using namespace std;
struct Node { array<int,26> next; int fail=0, head=-1; Node(){next.fill(-1);} };
struct Query {int l,r; string dna;};
struct Event {int bound, id, sign; bool operator<(const Event& o) const {return bound<o.bound;}};
int main(){
 ios::sync_with_stdio(false); cin.tie(nullptr);
 int n; cin>>n;
 vector<Node> tr(1); vector<int> terminal(n);
 for(int i=0;i<n;i++){
  string s; cin>>s; int v=0;
  for(char c:s){int x=c-'a'; if(tr[v].next[x]<0){tr[v].next[x]=tr.size(); tr.emplace_back();} v=tr[v].next[x];}
  terminal[i]=v;
 }
 vector<int> health(n); for(int &x:health)cin>>x;
 int q; cin>>q; vector<Query> queries(q); vector<Event> events; events.reserve(2*q);
 for(int i=0;i<q;i++){cin>>queries[i].l>>queries[i].r>>queries[i].dna;events.push_back({queries[i].l-1,i,-1});events.push_back({queries[i].r,i,1});}
 queue<int> bfs;
 for(int c=0;c<26;c++){int u=tr[0].next[c];if(u<0)tr[0].next[c]=0;else bfs.push(u);}
 while(!bfs.empty()){
  int v=bfs.front();bfs.pop();
  for(int c=0;c<26;c++){
   int u=tr[v].next[c];
   if(u<0)tr[v].next[c]=tr[tr[v].fail].next[c];
   else {tr[u].fail=tr[tr[v].fail].next[c];bfs.push(u);}
  }
 }
 int m=tr.size(); vector<int> edgeNext(m,-1), tin(m), tout(m), cursor(m, -2);
 for(int v=1;v<m;v++){int f=tr[v].fail;edgeNext[v]=tr[f].head;tr[f].head=v;}
 int timer=0; vector<int> stack; stack.push_back(0);
 while(!stack.empty()){
  int v=stack.back();
  if(cursor[v]==-2){tin[v]=++timer;cursor[v]=tr[v].head;}
  if(cursor[v]==-1){tout[v]=timer;stack.pop_back();}
  else {int u=cursor[v];cursor[v]=edgeNext[u];stack.push_back(u);}
 }
 vector<long long> bit(m+2);
 auto add=[&](int p,long long delta){for(;p<=m;p+=p&-p)bit[p]+=delta;};
 auto get=[&](int p){long long z=0;for(;p>0;p-=p&-p)z+=bit[p];return z;};
 sort(events.begin(),events.end());vector<long long> ans(q);int active=0;
 for(const Event &ev:events){
  while(active<=ev.bound){int v=terminal[active];add(tin[v],health[active]);add(tout[v]+1,-health[active]);active++;}
  int v=0;long long total=0;
  for(char c:queries[ev.id].dna){v=tr[v].next[c-'a'];total+=get(tin[v]);}
  ans[ev.id]+=ev.sign*total;
 }
 auto [mn,mx]=minmax_element(ans.begin(),ans.end());cout<<*mn<<' '<<*mx<<'\n';
}
