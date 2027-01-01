#include<bits/stdc++.h>
using namespace std;
int main(){
 long long m=1000000007;
 int n;
 while(cin>>n){
 long long a=0,b=1;
 while(n--){
 long long t=(10*b-a+m)%m;
 a=b;b=t;
 }
 cout<<b<<endl;
 }
 return 0;
}
