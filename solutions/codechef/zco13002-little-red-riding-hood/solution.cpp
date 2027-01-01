#include<bits/stdc++.h>
using namespace std;
int main(){
 int n,m;cin>>n>>m;
 vector<vector<int>>a(n+1,vector<int>(n+1)),ok=a;
 for(int i=1;i<=n;i++)
 for(int j=1;j<=n;j++)cin>>a[i][j];
 while(m--){
 int x,y,k;cin>>x>>y>>k;
 for(int i=max(1,x-k);i<=min(n,x+k);i++){
 int h=k-abs(x-i);
 for(int j=max(1,y-h);j<=min(n,y+h);j++)
 ok[i][j]=1;
 }
 }
 const int bad=-1000000000;
 vector<int>f(n+1,bad);f[1]=0;
 for(int i=1;i<=n;i++)
 for(int j=1;j<=n;j++){
 int u=max(f[j-1],f[j]);
 f[j]=ok[i][j]&&u!=bad?u+a[i][j]:bad;
 }
 if(f[n]==bad)cout<<"NO";
 else cout<<"YES"<<endl<<f[n];
 return 0;
}
