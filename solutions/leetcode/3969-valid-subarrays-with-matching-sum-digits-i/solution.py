class Solution:
    def countValidSubarrays(self, nums, x):
        ans = 0
        digit = str(x)
        for i in range(len(nums)):
            total = 0
            for j in range(i,len(nums)):
                total += nums[j]
                if total%10 == x and str(total)[0] == digit:
                    ans += 1
        return ans
