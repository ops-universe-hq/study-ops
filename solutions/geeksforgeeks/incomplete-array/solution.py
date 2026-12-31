class Solution:
    def countElements(self, arr):
        return max(arr)-min(arr)+1-len(set(arr))
