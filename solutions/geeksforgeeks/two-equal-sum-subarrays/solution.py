class Solution:
    def canSplit(self, arr):
        total = sum(arr)
        left = 0
        for i in range(len(arr)-1):
            left += arr[i]
            if 2*left==total:
                return True
        return False
