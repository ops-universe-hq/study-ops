#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,m,k;cin>>n>>m>>k;vector<pair<long long,long long>>r(n),b(m);
 for(auto &p:r)cin>>p.first>>p.second;for(auto &p:b)cin>>p.first>>p.second;
 vector<vector<long long>>dist(n,vector<long long>(m));vector<long long>values;values.reserve(n*m);
 for(int i=0;i<n;i++)for(int j=0;j<m;j++){long long dx=r[i].first-b[j].first,dy=r[i].second-b[j].second;dist[i][j]=dx*dx+dy*dy;values.push_back(dist[i][j]);}
 sort(values.begin(),values.end());values.erase(unique(values.begin(),values.end()),values.end());
 auto feasible=[&](long long limit){
  vector<vector<int>>adj(n);for(int i=0;i<n;i++)for(int j=0;j<m;j++)if(dist[i][j]<=limit)adj[i].push_back(j);
  vector<int>left(n,-1),right(m,-1),level(n);int matched=0;
  while(true){queue<int>q;fill(level.begin(),level.end(),-1);for(int i=0;i<n;i++)if(left[i]<0){level[i]=0;q.push(i);}bool reached=false;
   while(!q.empty()){int u=q.front();q.pop();for(int v:adj[u]){int w=right[v];if(w<0)reached=true;else if(level[w]<0){level[w]=level[u]+1;q.push(w);}}}
   if(!reached)break;
   function<bool(int)>dfs=[&](int u){for(int v:adj[u]){int w=right[v];if(w<0||(level[w]==level[u]+1&&dfs(w))){left[u]=v;right[v]=u;return true;}}level[u]=-1;return false;};
   for(int i=0;i<n;i++)if(left[i]<0&&dfs(i)){matched++;if(matched>=k)return true;}
  }
  return matched>=k;
 };
 int lo=0,hi=(int)values.size()-1;while(lo<hi){int mid=(lo+hi)/2;if(feasible(values[mid]))hi=mid;else lo=mid+1;}cout<<values[lo]<<'\n';
}
