class Solution:
    def smallestTrimmedNumbers(self, nums, queries):
        orders = {}
        ans = []
        for k,t in queries:
            if t not in orders:
                orders[t] = sorted(range(len(nums)),key=lambda i:nums[i][-t:])
            ans.append(orders[t][k-1])
        return ans
