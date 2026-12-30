class Solution:
    def numGoodSubarrays(self,nums,k):
        cnt=Counter({0:1})
        ans=p=0
        for x in nums:
            p=(p+x)%k
            ans+=cnt[p]
            cnt[p]+=1
        for x,n in Counter(nums).items():
            d=k//gcd(x,k)
            m=n//d
            ans-=n*m-d*m*(m+1)//2
        return ans
