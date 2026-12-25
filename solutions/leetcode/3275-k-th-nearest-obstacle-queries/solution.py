class Solution:
    def resultsArray(self, queries: list[list[int]], k: int) -> list[int]:
        import heapq
        h=[];ans=[]
        for x,y in queries:
            d=abs(x)+abs(y);heapq.heappush(h,-d)
            if len(h)>k:heapq.heappop(h)
            ans.append(-h[0] if len(h)==k else -1)
        return ans
