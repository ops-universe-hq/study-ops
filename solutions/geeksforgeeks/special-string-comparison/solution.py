class Solution:
    def compareStrings(self, s1, s2):
        def key(s):
            return [110.5 if c=='#' else ord(c) for c in s.replace('ng','#')]
        a,b = key(s1),key(s2)
        return (a>b)-(a<b)
