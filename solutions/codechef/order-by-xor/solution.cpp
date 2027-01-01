#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int a,b,c;cin>>a>>b>>c;
 int u=1<<(31-__builtin_clz(a^b));
 int v=1<<(31-__builtin_clz(b^c));
 int x=(a&u)|(b&v);
 cout<<(u==v?-1:x)<<'\n';
 }
 return 0;
}
