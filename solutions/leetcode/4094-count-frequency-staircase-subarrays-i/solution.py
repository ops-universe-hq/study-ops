class Solution:
    def countStaircase(self, nums):
        ans = 0
        n = len(nums)
        for i in range(n):
            remaining = {}
            need = 0
            for j in range(i,n):
                x = nums[j]
                if x not in remaining:
                    remaining[x] = len(remaining)+1
                    need += remaining[x]
                if remaining[x] == 0:
                    break
                remaining[x] -= 1
                need -= 1
                if need == 0:
                    ans += 1
                if need > n-j-1:
                    break
        return ans
