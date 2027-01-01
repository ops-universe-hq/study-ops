int calculateMaxProfit(vector<int>& a) {
 int prev=0,cash=0,hold=-2000000000;
 for(int x:a){
 int t=max(cash,hold+x);
 hold=max(hold,prev-x);
 prev=cash;cash=t;
 }
 return cash;
}
