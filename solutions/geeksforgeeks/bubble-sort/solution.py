class Solution:
    def bubbleSort(self, arr):
        end = len(arr)
        while end > 1:
            last = 0
            for i in range(1,end):
                if arr[i-1] > arr[i]:
                    arr[i-1],arr[i] = arr[i],arr[i-1]
                    last = i
            end = last
