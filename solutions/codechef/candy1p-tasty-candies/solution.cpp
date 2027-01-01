#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 vector<int>a(n);
 for(int&x:a)cin>>x;
 long long f[2]={},ans=LLONG_MIN;
 for(int x:a){
 int k;cin>>k;
 f[k]=max(0LL,f[k])+x;
 ans=max(ans,f[k]);
 }
 cout<<ans<<endl;
 }
}
