class Solution:
    def binSort(self,arr):
        z=arr.count(0)
        for i in range(len(arr)):
            arr[i]=int(i>=z)
