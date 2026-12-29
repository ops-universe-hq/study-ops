class Solution:
    def findMaxProduct(self, arr):
        if len(arr) == 1:
            return arr[0]
        a = [x for x in arr if x]
        neg = [x for x in a if x < 0]
        if len(neg)%2:
            a.remove(max(neg))
        if not a:
            return 0
        ans = 1
        for x in a:
            ans = ans*x % 1000000007
        return ans
