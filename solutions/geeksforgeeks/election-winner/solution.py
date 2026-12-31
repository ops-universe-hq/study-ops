class Solution:
    def winner(self, arr):
        from collections import Counter
        counts = Counter(arr)
        best = min(counts,key=lambda x:(-counts[x],x))
        return [best,str(counts[best])]
