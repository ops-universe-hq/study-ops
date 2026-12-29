#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int t;cin>>t;while(t--){
  int n;cin>>n;vector<vector<int>>g(n+1);
  for(int i=0;i<n-1;i++){int u,v;cin>>u>>v;g[u].push_back(v);g[v].push_back(u);}
  int guesses,k;cin>>guesses>>k;
  unordered_set<long long> said;said.reserve(guesses*2+1);
  auto key=[&](int u,int v){return 1LL*u*(n+1)+v;};
  for(int i=0;i<guesses;i++){int u,v;cin>>u>>v;said.insert(key(u,v));}
  vector<int> parent(n+1),order;order.reserve(n);order.push_back(1);parent[1]=-1;
  for(size_t i=0;i<order.size();i++){int u=order[i];for(int v:g[u])if(v!=parent[u]){parent[v]=u;order.push_back(v);}}
  int initial=0;for(int v=2;v<=n;v++)initial+=said.count(key(parent[v],v));
  vector<int> score(n+1);score[1]=initial;int wins=initial>=k;
  for(int u:order)for(int v:g[u])if(v!=parent[u]){score[v]=score[u]-said.count(key(u,v))+said.count(key(v,u));wins+=score[v]>=k;}
  int d=gcd(wins,n);cout<<wins/d<<'/'<<n/d<<'\n';
 }
}
