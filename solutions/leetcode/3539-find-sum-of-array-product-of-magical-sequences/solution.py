class Solution:
    def magicalSum(self,m,k,nums):
        mod = 10**9+7
        @cache
        def dp(i,left,ones,carry):
            if ones<0 or ones>left+carry.bit_count(): return 0
            if left==0: return int(ones==carry.bit_count())
            if i==len(nums): return 0
            ans = 0
            power = 1
            for c in range(left+1):
                v = carry+c
                ans += comb(left,c)*power*dp(i+1,left-c,ones-(v&1),v>>1)
                power = power*nums[i]%mod
            return ans%mod
        return dp(0,m,k,0)
