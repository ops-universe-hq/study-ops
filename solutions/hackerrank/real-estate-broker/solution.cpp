#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,m;cin>>n>>m;
 vector<pair<int,int>> clients(n),houses(m);
 for(auto &x:clients)cin>>x.first>>x.second;
 for(auto &x:houses)cin>>x.first>>x.second;
 sort(clients.rbegin(),clients.rend());sort(houses.rbegin(),houses.rend());
 multiset<int> prices;int j=0,ans=0;
 for(auto client:clients){
  while(j<m&&houses[j].first>client.first){prices.insert(houses[j].second);j++;}
  auto it=prices.upper_bound(client.second);
  if(it==prices.begin())continue;
  --it;prices.erase(it);ans++;
 }
 cout<<ans<<'\n';
}
