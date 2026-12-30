class Solution:
    def findSum(self, n):
        s = str(n)
        return int(s.replace('5','6'))+int(s.replace('6','5'))
