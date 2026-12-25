class Solution:
    def countSubarrays(self, nums, k):
        pivot = nums.index(k)
        counts = {0:1}
        balance = 0
        for i in range(pivot-1,-1,-1):
            balance += 1 if nums[i] > k else -1
            counts[balance] = counts.get(balance,0)+1
        ans = balance = 0
        for x in nums[pivot:]:
            balance += (x > k) - (x < k)
            ans += counts.get(-balance,0) + counts.get(1-balance,0)
        return ans
