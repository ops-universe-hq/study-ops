class Solution:
    def halveArray(self, nums: list[int]) -> int:
        import heapq
        heap=[-float(x) for x in nums];heapq.heapify(heap);target=sum(nums)/2;removed=0;ans=0
        while removed<target:
            x=-heapq.heappop(heap)/2;removed+=x;ans+=1;heapq.heappush(heap,-x)
        return ans
