class Solution:
    def vowelStrings(self, words, queries):
        prefix = [0]
        for w in words:
            prefix.append(prefix[-1]+(w[0] in 'aeiou' and w[-1] in 'aeiou'))
        return [prefix[b+1]-prefix[a] for a,b in queries]
