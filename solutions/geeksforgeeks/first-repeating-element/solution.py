class Solution:
    def firstRepeated(self, arr):
        from collections import Counter
        freq = Counter(arr)
        return next((i for i,v in enumerate(arr,1) if freq[v]>1),-1)
