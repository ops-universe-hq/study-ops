class Solution:
    def minProduct(self, arr, k):
        result = 1
        for x in sorted(arr)[:k]:
            result = result*x%1000000007
        return result
