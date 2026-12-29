class Solution:
    def fascinating(self, n):
        return sorted(str(n)+str(n*2)+str(n*3))==list('123456789')
