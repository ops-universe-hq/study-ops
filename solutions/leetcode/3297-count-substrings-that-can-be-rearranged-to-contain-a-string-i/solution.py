class Solution:
    def validSubstringCount(self, word1, word2):
        from collections import Counter
        need = Counter(word2)
        missing = len(word2)
        left = total = 0
        for x in word1:
            missing -= need[x]>0
            need[x] -= 1
            while not missing:
                c = word1[left]
                need[c] += 1
                missing += need[c]>0
                left += 1
            total += left
        return total
