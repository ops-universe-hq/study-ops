class Solution:
    def decode(self,encoded):
        first=0
        for i in range(1,len(encoded)+2): first^=i
        for x in encoded[1::2]: first^=x
        out=[first]
        for x in encoded: out.append(x^out[-1])
        return out
