class Solution:
    def reverseWords(self, s):
        words = s.split()
        def count(w):
            return sum(c in 'aeiou' for c in w)
        k = count(words[0])
        for i in range(1,len(words)):
            if count(words[i])==k:
                words[i] = words[i][::-1]
        return ' '.join(words)
