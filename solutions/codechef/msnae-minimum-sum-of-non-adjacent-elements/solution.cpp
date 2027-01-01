#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 long long a=0,b=0,m=LLONG_MAX;
 while(n--){
 long long x;cin>>x;
 m=min(m,x);
 long long v=min(b,a+x);a=b;b=v;
 }
 cout<<(b?b:m)<<endl;
 }
 return 0;
}
