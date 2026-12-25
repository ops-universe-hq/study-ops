class Solution:
    def maxEqualFreq(self, nums):
        from collections import Counter
        count = Counter()
        freq = Counter()
        ans = m = 0
        for i,x in enumerate(nums,1):
            freq[count[x]] -= 1
            count[x] += 1
            freq[count[x]] += 1
            m = max(m,count[x])
            if m==1 or m*freq[m]==i-1 or (m-1)*freq[m-1]+m==i:
                ans = i
        return ans
