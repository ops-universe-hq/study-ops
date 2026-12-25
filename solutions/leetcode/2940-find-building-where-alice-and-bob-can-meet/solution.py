class Solution:
    def leftmostBuildingQueries(self, heights, queries):
        import heapq
        wait=[[] for _ in heights]
        ans=[-1]*len(queries)
        for i,(a,b) in enumerate(queries):
            if a>b: a,b=b,a
            if a==b or heights[a]<heights[b]: ans[i]=b
            else: wait[b].append((heights[a],i))
        heap=[]
        for j,h in enumerate(heights):
            while heap and heap[0][0]<h:
                ans[heapq.heappop(heap)[1]]=j
            for pair in wait[j]: heapq.heappush(heap,pair)
        return ans
