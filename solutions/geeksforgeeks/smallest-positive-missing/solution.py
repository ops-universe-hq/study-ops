class Solution:
    def missingNumber(self, arr):
        n = len(arr)
        for i in range(n):
            while 1<=arr[i]<=n and arr[arr[i]-1]!=arr[i]:
                j = arr[i]-1
                arr[i],arr[j] = arr[j],arr[i]
        for i,x in enumerate(arr,1):
            if x != i:
                return i
        return n+1
