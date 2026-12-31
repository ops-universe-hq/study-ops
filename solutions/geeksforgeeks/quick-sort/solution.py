class Solution:
    def partition(self, arr, low, high):
        pivot = arr[(low+high)//2]
        i,j = low,high
        while True:
            while arr[i]<pivot:
                i += 1
            while arr[j]>pivot:
                j -= 1
            if i>=j:
                return j
            arr[i],arr[j] = arr[j],arr[i]
            i,j = i+1,j-1
    def quickSort(self, arr, low, high):
        stack = [(low,high)]
        while stack:
            l,r = stack.pop()
            if l<r:
                p = self.partition(arr,l,r)
                stack.extend([(l,p),(p+1,r)])
