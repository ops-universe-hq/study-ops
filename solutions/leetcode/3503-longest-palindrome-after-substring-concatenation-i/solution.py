class Solution:
    def longestPalindrome(self, s, t):
        def parts(word):
            return {word[i:j] for i in range(len(word)+1) for j in range(i,len(word)+1)}
        a,b = parts(s),parts(t)
        return max(len(x+y) for x in a for y in b if x+y==(x+y)[::-1])
