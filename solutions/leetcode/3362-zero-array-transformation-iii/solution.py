class Solution:
    def maxRemoval(self, nums, queries):
        import heapq
        queries.sort()
        heap = []
        ends = [0]*(len(nums)+1)
        active = used = j = 0
        for i,x in enumerate(nums):
            active -= ends[i]
            while j<len(queries) and queries[j][0]<=i:
                heapq.heappush(heap,-queries[j][1])
                j += 1
            while active<x:
                if not heap or -heap[0]<i:
                    return -1
                end = -heapq.heappop(heap)
                ends[end+1] += 1
                used += 1
                active += 1
        return len(queries)-used
