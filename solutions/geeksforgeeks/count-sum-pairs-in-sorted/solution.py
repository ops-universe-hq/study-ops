class Solution:
    def countPairs(self, arr, target):
        ans = 0
        freq = {}
        for x in arr:
            ans += freq.get(target-x,0)
            freq[x] = freq.get(x,0)+1
        return ans
