class Solution:
    def countOfPeaks(self, nums, queries):
        from sortedcontainers import SortedList
        n = len(nums)
        def peak(i):
            return nums[i-1]<nums[i]>nums[i+1]
        s = SortedList(i for i in range(1,n-1) if peak(i))
        ans = []
        for op,a,b in queries:
            if op==1:
                ans.append(max(0,s.bisect_left(b)-s.bisect_right(a)))
            else:
                nums[a] = b
                for j in range(max(1,a-1),min(n-1,a+2)):
                    s.discard(j)
                    if peak(j):
                        s.add(j)
        return ans
