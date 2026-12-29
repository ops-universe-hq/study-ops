class Solution:
    def minOps(self, arr):
        bad = sum(arr[i] != arr[-i-1] for i in range(len(arr)//2))
        return (bad+1)//2
