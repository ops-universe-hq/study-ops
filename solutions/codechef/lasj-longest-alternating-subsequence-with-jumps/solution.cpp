#include<bits/stdc++.h>
using namespace std;
int main(){
 int n;long long k;
 while(cin>>n>>k){
 k=max(1LL,k);
 long long lo,hi,x;cin>>lo;hi=lo;
 int dir=0,ans=1;
 for(int i=1;i<n;i++){
 cin>>x;
 if(dir<=0&&x-lo>=k){dir=1;hi=x;ans++;}
 else if(dir>=0&&hi-x>=k){dir=-1;lo=x;ans++;}
 else{hi=max(hi,x);lo=min(lo,x);}
 }
 cout<<ans<<endl;
 }
 return 0;
}
