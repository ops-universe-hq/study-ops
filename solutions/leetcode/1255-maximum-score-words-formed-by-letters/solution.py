from collections import Counter

class Solution:
    def maxScoreWords(self, words: list[str], letters: list[str], score: list[int]) -> int:
        left_counts = Counter(letters)
        word_counts = [Counter(word) for word in words]
        word_scores = []
        for wc in word_counts:
            s = 0
            for char, count in wc.items():
                s += count * score[ord(char) - ord('a')]
            word_scores.append(s)

        n = len(words)
        max_score = 0

        def backtrack(index, current_score, current_letters):
            nonlocal max_score
            max_score = max(max_score, current_score)

            if index == n:
                return

            # Pruning: Even if we take all remaining words, we can't beat max_score
            remaining_max_score = sum(word_scores[i] for i in range(index, n))
            if current_score + remaining_max_score <= max_score:
                return

            # Option 1: Do not include words[index]
            backtrack(index + 1, current_score, current_letters)

            # Option 2: Include words[index] if possible
            wc = word_counts[index]
            if all(current_letters[char] >= wc[char] for char in wc):
                # Subtract letters
                for char in wc:
                    current_letters[char] -= wc[char]

                backtrack(index + 1, current_score + word_scores[index], current_letters)

                # Restore letters
                for char in wc:
                    current_letters[char] += wc[char]

        backtrack(0, 0, left_counts)
        return max_score
