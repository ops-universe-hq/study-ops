class Solution:
    def selectionSort(self, arr):
        for i in range(len(arr)-1):
            j = min(range(i,len(arr)),key=arr.__getitem__)
            arr[i],arr[j] = arr[j],arr[i]
        return arr
