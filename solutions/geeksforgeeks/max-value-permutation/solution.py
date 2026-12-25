class Solution:
    def maxValue(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        arr.sort()
        ans = 0
        for i in range(len(arr)):
            ans = (ans + arr[i] * i) % MOD
        return ans
