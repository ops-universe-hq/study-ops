class Solution:
    def insertionSort(self, arr):
        for i in range(1,len(arr)):
            x = arr[i]
            j = i
            while j and arr[j-1] > x:
                arr[j] = arr[j-1]
                j -= 1
            arr[j] = x
