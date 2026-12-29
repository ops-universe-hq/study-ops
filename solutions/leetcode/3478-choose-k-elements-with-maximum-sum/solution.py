class Solution:
    def findMaxSum(self, nums1, nums2, k):
        import heapq
        from itertools import groupby
        heap = []
        total = 0
        ans = [0]*len(nums1)
        order = sorted(range(len(nums1)),key=nums1.__getitem__)
        for _,group in groupby(order,key=nums1.__getitem__):
            ids = list(group)
            for i in ids:
                ans[i] = total
            for i in ids:
                heapq.heappush(heap,nums2[i])
                total += nums2[i]
                if len(heap)>k:
                    total -= heapq.heappop(heap)
        return ans
