class Solution:
    def posNegPair(self, arr):
        from collections import Counter
        freq = Counter(arr)
        ans = []
        for x in arr:
            if x and freq[x] and freq[-x]:
                ans.extend([x,-x])
                freq[x] -= 1
                freq[-x] -= 1
        return ans
