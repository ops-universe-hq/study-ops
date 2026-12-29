class Solution:
    def minimumTimeToInitialState(self, word, k):
        for i in range(k,len(word),k):
            if word.startswith(word[i:]):
                return i//k
        return (len(word)+k-1)//k
