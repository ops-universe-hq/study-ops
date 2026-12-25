class Solution:
    def selfDividingNumbers(self, left, right):
        return [x for x in range(left,right+1) if all(c!='0' and x%int(c)==0 for c in str(x))]
