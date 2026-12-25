class Solution:
    def minNumberOperations(self, target):
        return sum(max(0,a-b) for a,b in zip(target,[0]+target))
