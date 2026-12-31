class Solution:
    def minIncrements(self, arr):
        arr.sort()
        total = 0
        for i in range(1,len(arr)):
            y = max(arr[i],arr[i-1]+1)
            total += y-arr[i]
            arr[i] = y
        return total
