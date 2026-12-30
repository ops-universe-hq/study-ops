class Solution:
    def convertToEven(self, s):
        return s.count('eo')+s.startswith('o')
