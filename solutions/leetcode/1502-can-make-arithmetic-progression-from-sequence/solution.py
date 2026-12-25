class Solution:
    def canMakeArithmeticProgression(self, arr):
        arr.sort()
        d = arr[1]-arr[0]
        return all(b-a == d for a,b in zip(arr,arr[1:]))
