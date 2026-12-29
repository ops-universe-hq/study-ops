#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int t;cin>>t;
 while(t--){
  int n,m;cin>>n>>m;
  vector<vector<pair<int,int>>> g(n+1);
  for(int i=0;i<m;i++){int u,v,w;cin>>u>>v>>w;g[u].push_back({v,w});g[v].push_back({u,w});}
  int s;cin>>s;
  const long long INF=LLONG_MAX/4;
  vector<long long> d(n+1,INF);d[s]=0;
  priority_queue<pair<long long,int>,vector<pair<long long,int>>,greater<pair<long long,int>>> pq;
  pq.push({0,s});
  while(!pq.empty()){
   auto [du,u]=pq.top();pq.pop();if(du!=d[u])continue;
   for(auto [v,w]:g[u])if(du+w<d[v]){d[v]=du+w;pq.push({d[v],v});}
  }
  bool first=true;
  for(int v=1;v<=n;v++)if(v!=s){if(!first)cout<<' ';first=false;cout<<(d[v]==INF?-1:d[v]);}
  cout<<'\n';
 }
}
