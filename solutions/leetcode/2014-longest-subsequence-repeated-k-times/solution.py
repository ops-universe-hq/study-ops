class Solution:
    def longestSubsequenceRepeatedK(self, s, k):
        from collections import Counter
        letters = sorted(c for c,v in Counter(s).items() if v>=k)
        q = ['']
        for prefix in q:
            for c in letters:
                word = prefix+c
                stream = iter(s)
                if all(x in stream for x in word*k):
                    q.append(word)
        return q[-1]
