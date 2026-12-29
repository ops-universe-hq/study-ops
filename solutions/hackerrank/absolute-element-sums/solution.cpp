#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n;cin>>n;vector<long long>a(n);
 for(auto &x:a)cin>>x;
 sort(a.begin(),a.end());vector<long long>pref(n+1);
 for(int i=0;i<n;i++)pref[i+1]=pref[i]+a[i];
 int q;cin>>q;long long shift=0;
 while(q--){
  long long x;cin>>x;shift+=x;
  int k=lower_bound(a.begin(),a.end(),-shift)-a.begin();
  long long ans=pref[n]-2*pref[k]+shift*(n-2LL*k);
  cout<<ans<<'\n';
 }
}
