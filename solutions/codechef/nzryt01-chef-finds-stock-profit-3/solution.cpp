long long calculateMaxProfit(vector<int>& prices){
 long long a=-4000000000LL,b=0,c=a,d=0;
 for(long long x:prices){
 a=max(a,-x);
 b=max(b,a+x);
 c=max(c,b-x);
 d=max(d,c+x);
 }
 return d;
}
