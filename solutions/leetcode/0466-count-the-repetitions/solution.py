class Solution:
    def getMaxRepetitions(self, s1, n1, s2, n2):
        j = blocks = count = 0
        seen = {}
        while blocks < n1:
            if j in seen:
                b,c = seen[j]
                repeats = (n1-blocks)//(blocks-b)
                if repeats:
                    blocks += repeats*(blocks-b)
                    count += repeats*(count-c)
                    continue
            seen[j] = blocks,count
            for ch in s1:
                if ch == s2[j]:
                    j += 1
                    if j == len(s2):
                        count += 1
                        j = 0
            blocks += 1
        return count//n2
