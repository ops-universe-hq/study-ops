class Solution:
    def countOfSubstrings(self, word, k):
        def atleast(t):
            freq = {}
            left = consonants = total = 0
            for x in word:
                if x in 'aeiou':
                    freq[x] = freq.get(x,0)+1
                else:
                    consonants += 1
                while len(freq)==5 and consonants>=t:
                    y = word[left]
                    left += 1
                    if y in freq:
                        freq[y] -= 1
                        if not freq[y]:
                            del freq[y]
                    else:
                        consonants -= 1
                total += left
            return total
        return atleast(k)-atleast(k+1)
