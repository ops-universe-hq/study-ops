class Solution:
    def longestWord(self, words):
        valid={''}
        best=''
        for word in sorted(words):
            if word[:-1] in valid:
                valid.add(word)
                if len(word)>len(best): best=word
        return best
