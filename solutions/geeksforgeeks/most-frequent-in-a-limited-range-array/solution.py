class Solution:
    def maxRepeating(self, k, arr):
        from collections import Counter
        freq = Counter(arr)
        return min(freq,key=lambda x: (-freq[x],x))
