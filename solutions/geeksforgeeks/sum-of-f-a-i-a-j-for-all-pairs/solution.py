class Solution:
    def sum(self, arr):
        freq = {}
        total = ans = 0
        for i,x in enumerate(arr):
            ans += i*x-total-freq.get(x-1,0)+freq.get(x+1,0)
            freq[x] = freq.get(x,0)+1
            total += x
        return ans
