#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 vector<int>a(n),f(n+1);
 for(int&x:a)cin>>x;
 for(int j=1;j<=n;j++){
 vector<bool>seen(1003);int m=0;
 for(int i=j-1;i>=0;i--){
 if(a[i]<=1000)seen[a[i]]=true;
 while(seen[m])++m;
 f[j]=max(f[j],f[i]+m);
 }
 }
 cout<<f[n]<<endl;
 }
 return 0;
}
