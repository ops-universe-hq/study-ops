class Solution:
    def countPairs(self, words):
        counts = {}
        total = 0
        for word in words:
            key = bytes((ord(y)-ord(x))%26 for x,y in zip(word,word[1:]))
            n = counts.get(key,0)
            total += n
            counts[key] = n+1
        return total
