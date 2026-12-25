class Solution:
    def pairAndSum(self, arr):
        ans = 0
        for i in range(32):
            count = 0
            for x in arr:
                if (x & (1 << i)):
                    count += 1
            ans += (count * (count - 1) // 2) * (1 << i)
        return ans
