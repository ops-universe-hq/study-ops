#include<bits/stdc++.h>
using namespace std;
int main(){
 int t;cin>>t;
 while(t--){
 int n,y,z=0;cin>>n>>y;
 while(n--){int x;cin>>x;z|=x;}
 cout<<((z|y)==y?(z^y):-1)<<endl;
 }
 return 0;
}
