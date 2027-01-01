int calculateMaxProfit(vector<int>& a,int fee){
 int f=0,h=-1000000000;
 for(int x:a){
 h=max(h,f-x);
 f=max(f,h+x-fee);
 }
 return f;
}
