class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        from collections import Counter

        # Extract letters from licensePlate and convert to lowercase
        plate_chars = [c.lower() for c in licensePlate if c.isalpha()]
        plate_counts = Counter(plate_chars)

        shortest_word = None

        for word in words:
            word_counts = Counter(word)
            # Check if word is a completing word
            valid = True
            for char, count in plate_counts.items():
                if word_counts[char] < count:
                    valid = False
                    break

            if valid:
                if shortest_word is None or len(word) < len(shortest_word):
                    shortest_word = word

        return shortest_word
