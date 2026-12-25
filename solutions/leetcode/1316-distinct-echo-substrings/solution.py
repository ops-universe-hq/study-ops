class Solution:
    def distinctEchoSubstrings(self, text):
        n = len(text)
        ans = 0
        for k in range(1,n//2+1):
            seen = set()
            count = 0
            for j in range(k,n):
                count = count+1 if text[j]==text[j-k] else 0
                if count>=k:
                    seen.add(text[j-k+1:j+1])
            ans += len(seen)
        return ans
