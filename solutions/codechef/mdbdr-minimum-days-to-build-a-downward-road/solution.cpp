#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;
 while(cin>>n){
 vector<long long>a(n);
 for(auto&x:a)cin>>x;
 auto ok=[&](long long days){
 long long v=a[0],cap=days*days;
 for(int i=1;i<n;i++){
 long long x=max(0LL,a[i]-v+1);
 if(days>=2&&(x==2||x==cap-2))x++;
 if(x>cap)return false;
 v=a[i]-x;
 }
 return true;
 };
 int l=-1,h=100000;
 while(h-l>1){
 int m=(l+h)/2;
 if(ok(m))h=m;else l=m;
 }
 cout<<h<<endl;
 }
 return 0;
}
