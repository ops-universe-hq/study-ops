#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;cin>>n;
 long long a=0,b=0,c=0;
 while(n--){
 int x;cin>>x;
 long long best=max(a,max(b,c));
 c=b+x;b=a+x;a=best;
 }
 cout<<max(a,max(b,c))<<endl;
 return 0;
}
