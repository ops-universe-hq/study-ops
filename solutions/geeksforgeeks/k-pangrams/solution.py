class Solution:
    def kPangram(self, s, k):
        a = s.replace(' ','')
        return len(a)>=26 and 26-len(set(a))<=k
