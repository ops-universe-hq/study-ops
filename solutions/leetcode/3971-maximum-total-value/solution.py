class Solution:
    def maxTotalValue(self,value,decay,m):
        lo,hi=0,max(value)
        while lo<hi:
            mid=(lo+hi)//2
            cnt=sum((x-mid+d-1)//d for x,d in zip(value,decay) if x>mid)
            if cnt>m: lo=mid+1
            else: hi=mid
        ans=m*lo
        for x,d in zip(value,decay):
            if x>lo:
                t=(x-lo+d-1)//d
                ans+=t*(x-lo)-d*t*(t-1)//2
        return ans%1000000007
