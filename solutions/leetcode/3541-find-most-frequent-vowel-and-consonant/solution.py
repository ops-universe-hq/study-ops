class Solution:
    def maxFreqSum(self, s: str) -> int:
        from collections import Counter
        counts = Counter(s)
        vowels = set("aeiou")

        max_vowel = 0
        max_consonant = 0

        for char, freq in counts.items():
            if char in vowels:
                if freq > max_vowel:
                    max_vowel = freq
            else:
                if freq > max_consonant:
                    max_consonant = freq

        return max_vowel + max_consonant
