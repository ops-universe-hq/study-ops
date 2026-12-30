class Solution:
    def totalBeauty(self,nums):
        mod=1000000007
        m=max(nums)
        phi=list(range(m+1))
        div=[[] for _ in range(m+1)]
        bit=[None]
        for d in range(1,m+1):
            prime=d>1 and phi[d]==d
            bit.append([0]*(m//d+1))
            for x in range(d,m+1,d):
                div[x].append(d)
                if prime: phi[x]-=phi[x]//d
        ans=0
        for x in nums:
            for d in div[x]:
                b=bit[d]
                i=x//d-1
                v=1
                while i:
                    v+=b[i]
                    i&=i-1
                v%=mod
                ans+=v*phi[d]
                i=x//d
                while i<len(b):
                    b[i]+=v
                    i+=i&-i
        return ans%mod
