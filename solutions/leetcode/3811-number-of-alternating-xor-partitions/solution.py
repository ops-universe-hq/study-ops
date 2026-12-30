class Solution:
    def alternatingXOR(self, nums, target1, target2):
        mod = 1000000007
        even,odd = {0:1},{}
        p = 0
        for x in nums:
            p ^= x
            a,b = even.get(p^target1,0),odd.get(p^target2,0)
            odd[p] = (odd.get(p,0)+a)%mod
            even[p] = (even.get(p,0)+b)%mod
        return (a+b)%mod
