class Solution:
    def rowWithMax1s(self, arr):
        j = len(arr[0])-1
        ans = -1
        for i,row in enumerate(arr):
            while j>=0 and row[j]:
                j -= 1
                ans = i
        return ans
