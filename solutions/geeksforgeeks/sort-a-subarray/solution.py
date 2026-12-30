class Solution:
    def partSort(self, arr, l, r):
        arr[l:r+1] = sorted(arr[l:r+1])
        return arr
