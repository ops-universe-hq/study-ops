class Solution:
    def medianSlidingWindow(self, nums, k):
        from sortedcontainers import SortedList
        window = SortedList()
        ans = []
        for i,x in enumerate(nums):
            window.add(x)
            if i >= k:
                window.remove(nums[i-k])
            if i >= k-1:
                ans.append((window[k//2]+window[(k-1)//2])/2)
        return ans
