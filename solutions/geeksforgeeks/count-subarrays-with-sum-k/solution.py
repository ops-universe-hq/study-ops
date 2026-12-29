class Solution:
    def subArraySum(self, arr, k):
        freq = {0:1}
        s = ans = 0
        for x in arr:
            s += x
            ans += freq.get(s-k,0)
            freq[s] = freq.get(s,0)+1
        return ans
