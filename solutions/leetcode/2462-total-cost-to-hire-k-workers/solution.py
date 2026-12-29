class Solution:
    def totalCost(self, costs, k, candidates):
        import heapq
        n = len(costs)
        left,right = candidates,max(candidates,n-candidates)-1
        heap = [(costs[i],i) for i in range(n) if i<left or i>right]
        heapq.heapify(heap)
        total = 0
        for _ in range(k):
            cost,i = heapq.heappop(heap)
            total += cost
            if left<=right:
                if i<left:
                    heapq.heappush(heap,(costs[left],left))
                    left += 1
                else:
                    heapq.heappush(heap,(costs[right],right))
                    right -= 1
        return total
