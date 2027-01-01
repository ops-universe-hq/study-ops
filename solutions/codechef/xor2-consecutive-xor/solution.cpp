#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,z=0,x;cin>>n;
 for(int i=0;i<n;++i){cin>>x;z^=x;}
 cout<<((n%2||z==0)?"YES":"NO")<<'\n';
 }
 return 0;
}
