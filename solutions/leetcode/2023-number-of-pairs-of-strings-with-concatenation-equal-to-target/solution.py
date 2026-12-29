class Solution:
    def numOfPairs(self, nums, target):
        from collections import Counter
        freq = Counter(nums)
        total = 0
        for i in range(1,len(target)):
            a,b = target[:i],target[i:]
            total += freq[a]*(freq[b]-(a==b))
        return total
