class Solution:
    def topKFrequent(self, nums, k):
        from collections import Counter
        buckets = [[] for _ in range(len(nums)+1)]
        for x, count in Counter(nums).items():
            buckets[count].append(x)
        result = []
        for bucket in reversed(buckets):
            result.extend(bucket)
            if len(result) >= k:
                return result[:k]
