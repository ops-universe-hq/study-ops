class Solution:
    def longestBalanced(self, nums):
        best = 0
        for i in range(len(nums)):
            if len(nums)-i<=best:
                break
            seen = set()
            balance = 0
            for j in range(i,len(nums)):
                x = nums[j]
                if x not in seen:
                    seen.add(x)
                    balance += 1 if x%2 else -1
                if balance==0:
                    best = max(best,j-i+1)
        return best
