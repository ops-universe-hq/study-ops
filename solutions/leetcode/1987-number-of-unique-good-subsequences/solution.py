class Solution:
    def numberOfUniqueGoodSubsequences(self, binary):
        a = b = 0
        m = 1000000007
        for c in binary:
            if c=='1':
                b = (a+b+1)%m
            else:
                a = (a+b)%m
        return (a+b+int('0' in binary))%m
