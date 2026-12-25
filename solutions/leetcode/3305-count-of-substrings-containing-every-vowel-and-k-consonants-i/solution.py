class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        def at_least_k(k_val):
            if k_val < 0:
                return 0
            vowels = {'a', 'e', 'i', 'o', 'u'}
            vowel_count = {v: 0 for v in vowels}
            consonant_count = 0
            ans = 0
            left = 0

            for right in range(len(word)):
                char = word[right]
                if char in vowels:
                    vowel_count[char] += 1
                else:
                    consonant_count += 1

                while len(vowel_count) == 5 and all(vowel_count[v] > 0 for v in vowels) and consonant_count >= k_val:
                    ans += len(word) - right
                    left_char = word[left]
                    if left_char in vowels:
                        vowel_count[left_char] -= 1
                    else:
                        consonant_count -= 1
                    left += 1
            return ans

        return at_least_k(k) - at_least_k(k + 1)
