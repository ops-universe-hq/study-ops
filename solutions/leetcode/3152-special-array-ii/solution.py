class Solution:
    def isArraySpecial(self, nums, queries):
        prefix = [0]
        for a,b in zip(nums,nums[1:]):
            prefix.append(prefix[-1]+(a%2==b%2))
        return [prefix[l]==prefix[r] for l,r in queries]
