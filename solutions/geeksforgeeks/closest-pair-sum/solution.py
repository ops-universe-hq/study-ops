class Solution:
    def sumClosest(self, arr, target):
        arr.sort()
        l,r = 0,len(arr)-1
        ans = []
        best = float('inf')
        while l<r:
            s = arr[l]+arr[r]
            if abs(s-target)<best:
                best = abs(s-target)
                ans = [arr[l],arr[r]]
            if s<target:
                l += 1
            else:
                r -= 1
        return ans
