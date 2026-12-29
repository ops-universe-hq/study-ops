class Solution:
    def maxFreq(self,s,maxLetters,minSize,maxSize):
        from collections import Counter
        counts=Counter()
        for i in range(len(s)-minSize+1):
            word=s[i:i+minSize]
            if len(set(word))<=maxLetters: counts[word]+=1
        return max(counts.values(),default=0)
