class Solution:
    def validSequence(self, word1, word2):
        m = len(word2)
        last = [-1]*m
        j = m-1
        for i in reversed(range(len(word1))):
            if j>=0 and word1[i]==word2[j]:
                last[j] = i
                j -= 1
        ans = []
        used = False
        for i,c in enumerate(word1):
            j = len(ans)
            if c==word2[j]:
                ans.append(i)
            elif not used and (j==m-1 or last[j+1]>i):
                ans.append(i)
                used = True
            if len(ans)==m:
                return ans
        return []
