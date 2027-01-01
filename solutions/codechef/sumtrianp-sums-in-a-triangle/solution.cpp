#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 vector<int>f(n+1);
 for(int i=1;i<=n;i++){
 vector<int>g(n+1);
 for(int j=1;j<=i;j++){
 int x;cin>>x;
 g[j]=x+max(f[j-1],f[j]);
 }
 f.swap(g);
 }
 cout<<*max_element(f.begin(),f.end())<<endl;
 }
 return 0;
}
