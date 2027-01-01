#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 vector<int>f(n+1,-1000000000);
 f[1]=0;
 for(int i=1;i<=n;i++)
 for(int j=1;j<=n;j++){
 int x;cin>>x;
 f[j]=max(f[j],f[j-1])+x;
 }
 if(f[n]<0)cout<<"Bad Judges"<<endl;
 else cout<<fixed<<setprecision(10)<<double(f[n])/(2*n-3)<<endl;
 }
 return 0;
}
