#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,k;cin>>n>>k;
 int last=-1,ans=0;
 for(int i=0;i<n;i++){
 int x;cin>>x;
 if(x&1)last=i;
 if(i>=k-1&&last>i-k)++ans;
 }
 cout<<ans<<'\n';
 }
 return 0;
}
