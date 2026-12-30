class Solution:
    def mergeCharacters(self, s, k):
        while True:
            for i,c in enumerate(s):
                j = s.find(c,i+1,i+k+1)
                if j!=-1:
                    s = s[:j]+s[j+1:]
                    break
            else:
                return s
