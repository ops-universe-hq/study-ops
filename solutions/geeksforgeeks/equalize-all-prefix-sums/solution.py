class Solution:
    def optimalArray(self, arr):
        out = [0]
        for i in range(1,len(arr)):
            out.append(out[-1]+arr[i]-arr[i//2])
        return out
