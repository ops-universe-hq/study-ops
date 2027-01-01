class Solution {
public:
 int calculateMaxRobAmount(const vector<int>& a) {
 int n=a.size();
 if(n<2)return n?a[0]:0;
 int ans=0;
 for(int k=0;k<2;k++){
 int x=0,y=0;
 for(int i=k;i<n-1+k;i++){
 int z=max(y,x+a[i]);
 x=y;y=z;
 }
 ans=max(ans,y);
 }
 return ans;
 }
};
