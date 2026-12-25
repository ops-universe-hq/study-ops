class Solution:
    def longestValidWord(self, words):
        word_set = set(words)
        longest = ""

        for word in words:
            valid = True
            for i in range(1, len(word)):
                if word[:i] not in word_set:
                    valid = False
                    break

            if valid:
                if len(word) > len(longest):
                    longest = word
                elif len(word) == len(longest):
                    if longest == "" or word < longest:
                        longest = word

        return longest
