class Solution:
    def boomNumber(self, k):
        return bin(k+1)[3:].translate(str.maketrans('01','23'))
