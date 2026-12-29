class Solution:
    def countPartitions(self, nums, k):
        from collections import deque
        low,high = deque(),deque()
        prefix = [0,1]
        left = 0
        mod = 1000000007
        for i,x in enumerate(nums):
            while low and nums[low[-1]]>=x:
                low.pop()
            while high and nums[high[-1]]<=x:
                high.pop()
            low.append(i)
            high.append(i)
            while nums[high[0]]-nums[low[0]]>k:
                if low[0]==left:
                    low.popleft()
                if high[0]==left:
                    high.popleft()
                left += 1
            ways = (prefix[-1]-prefix[left])%mod
            prefix.append((prefix[-1]+ways)%mod)
        return ways
