#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n;cin>>n;
 unsigned long long u=0,x;
 while(n--){cin>>x;u|=x;}
 cout<<__builtin_popcountll(u)<<endl;
 }
 return 0;
}
