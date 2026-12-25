class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        import heapq
        jobs=sorted(zip(capital,profits));heap=[];i=0
        for _ in range(k):
            while i<len(jobs) and jobs[i][0]<=w:heapq.heappush(heap,-jobs[i][1]);i+=1
            if not heap:break
            w-=heapq.heappop(heap)
        return w
