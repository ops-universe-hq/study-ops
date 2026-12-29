class Solution:
    def countTriplets(self, arr, target):
        freq = {}
        count = 0
        for j,x in enumerate(arr):
            for k in range(j+1,len(arr)):
                count += freq.get(target-x-arr[k],0)
            freq[x] = freq.get(x,0)+1
        return count
