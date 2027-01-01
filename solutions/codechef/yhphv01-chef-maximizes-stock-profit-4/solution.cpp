long long calculateMaxProfit(int k, vector<int>& a) {
 int n=a.size();
 if(k>=n/2){
 long long ans=0;
 for(int i=1;i<n;i++)ans+=max(0,a[i]-a[i-1]);
 return ans;
 }
 vector<long long>f(k+1),h(k+1,-4000000000LL);
 for(long long x:a)for(int j=k;j>=1;--j){
 f[j]=max(f[j],h[j]+x);
 h[j]=max(h[j],f[j-1]-x);
 }
 return f[k];
}
