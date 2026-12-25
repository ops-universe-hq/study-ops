class Solution:
    def palindromePair(self, arr):
        def is_palindrome(s):
            return s == s[::-1]

        word_dict = {word: i for i, word in enumerate(arr)}

        for i, word in enumerate(arr):
            n = len(word)
            for j in range(n + 1):
                prefix = word[:j]
                suffix = word[j:]

                if is_palindrome(prefix):
                    rev_suffix = suffix[::-1]
                    if rev_suffix in word_dict and word_dict[rev_suffix] != i:
                        return True

                if j < n and is_palindrome(suffix):
                    rev_prefix = prefix[::-1]
                    if rev_prefix in word_dict and word_dict[rev_prefix] != i:
                        return True

        return False
