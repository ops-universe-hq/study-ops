class Solution:
    def minSoldiers(self, arr, k):
        return sum(sorted((-x)%k for x in arr)[:(len(arr)+1)//2])
