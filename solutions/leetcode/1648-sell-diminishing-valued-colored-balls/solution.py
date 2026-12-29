class Solution:
    def maxProfit(self,inventory,orders):
        a=sorted(inventory,reverse=True)+[0]
        ans=0
        for i,(x,y) in enumerate(zip(a,a[1:]),1):
            buy=min(orders,(x-y)*i)
            q,r=divmod(buy,i)
            ans+=i*q*(2*x-q+1)//2+r*(x-q)
            orders-=buy
            if not orders: break
        return ans%1000000007
